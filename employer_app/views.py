from operator import ne
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .models import Employer, ChatConversation, ChatMessage
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta

# Safe fallback defaults for variables used in dynamic question creation
# These will be overridden by local mappings where computed.
mapped_question_type = 'MCQ'
mapped_depth = 'Skill'
mapped_domain = 'TECH'
time_limit = timedelta(minutes=5)
from django.contrib import messages
import re
from django.views.decorators.cache import never_cache
from django.core.mail import BadHeaderError
from smtplib import SMTPException
import json
from django.http import JsonResponse
from django.contrib.auth import logout as auth_logout
from django.utils.dateparse import parse_datetime
from django.utils.dateparse import parse_duration
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime, timedelta
from django.utils.dateparse import parse_datetime
from django.template import Template, Context
from django.core.mail import send_mail
from django.conf import settings
import json
import logging
import pathlib
import ast
import uuid
import random
from django.core.serializers.json import DjangoJSONEncoder
from PyPDF2 import PdfReader, PdfWriter
import io
import os
import cv2
import numpy as np
from .models import Assessment, Question, Option
from django.db.models import Count, Q
# ...existing code...



from .models import (
    Assessment,
    CandidateInvite,
    CandidateDetail,
    Question,
    AdvancedDevOpsQuestion,
    CybersecurityQuestion,
    CybersecurityQuestion_Adv,
    JavaScriptQuestion,
    TestingQuestion,
    SQLQuestion,
    PythonQuestion,
    SAPSDQuestion,
    DetectionLog,
    JavaQuestion,
    CSharpQuestion,
    CppQuestion,
    DataScienceQuestion,
    SupportTicket,
    SupportMessage,
    InterviewCandidate,  # This should already be there
    InterviewFeedback,
        # <-- Added import for JavaQuestion
)

from .models import CandidateAnswer
ID_PATTERNS = {
    "pan": r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$",                       # PAN = 10 chars
    "aadhaar": r"^\d{12}$",                                     # Aadhaar = 12 digits
    "drivers-license": r"^[A-Z]{2}\d{2}[0-9A-Z]{11,13}$",        # DL = 15–17 chars (not just digits!)
    "passport": r"^[A-PR-WY][0-9]{7}$",                          # Passport = 1 letter + 7 digits
}

# --- Helper Functions for Safe String Operations ---
def safe_lower(value):
    """Safely convert a value to lowercase, handling None values"""
    if value is None:
        return None
    return str(value).lower()

def get_assessment_language_safe(assessment):
    """Safely get assessment language with null check"""
    if assessment is None:
        return None
    return safe_lower(assessment.language)

def get_assessment_level_safe(assessment):
    """Safely get assessment level with null check"""
    if assessment is None:
        return ""
    return assessment.level or ""

# --- Centralized Mappings for Models and Levels ---

MODEL_MAP = {
    "java": JavaQuestion,
    "python": PythonQuestion,
    "javascript": JavaScriptQuestion,
    "csharp": CSharpQuestion,
    "cpp": CppQuestion,
    "cybersecurity": CybersecurityQuestion_Adv,
    "cybersecurity-adv": CybersecurityQuestion,
    "sql": SQLQuestion,
    "devops": AdvancedDevOpsQuestion,
    "data-science": DataScienceQuestion,
    "testing": TestingQuestion,
    "sap": SAPSDQuestion,
}

# --- Utility: keep DB total_time in sync with UI computation ---
def _recompute_and_save_total_time(assessment):
    """Sum `time_limit` of all related questions and persist to `assessment.total_time`.
    This mirrors the UI calculation used for display so DB stays consistent.
    """
    try:
        questions_qs = assessment.questions.all()
        total_seconds = 0
        for q in questions_qs:
            try:
                if q.time_limit:
                    total_seconds += int(q.time_limit.total_seconds())
            except Exception:
                # Ignore malformed values; treat as zero to avoid breaking other flows
                pass
        total_seconds = max(0, int(total_seconds))
        assessment.total_time = timedelta(seconds=total_seconds)
        # Also persist a human-readable HH:MM string for DB friendliness
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        assessment.total_time_display = f"{hours:02}:{minutes:02}"
        assessment.save(update_fields=["total_time", "total_time_display"])
    except Exception:
        # Never break the user flow if recompute fails; just continue silently
        pass

LEVEL_MAP = {
    "fresher": "Beginner",
    "intermediate": "Intermediate",
    "experience": "Advanced",
}


FREE_EMAIL_DOMAINS = [
    'gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'aol.com',
    'protonmail.com', 'icloud.com', 'mail.com', 'yandex.com', 'zoho.com',
    'gmx.com', 'inbox.com', 'live.com', 'msn.com', 'rediffmail.com',
    'web.de', 't-online.de', 'laposte.net', 'orange.fr', 'free.fr',
    'wanadoo.fr', 'libero.it', 'virgilio.it', 'abv.bg', 'mail.ru',
    'rambler.ru', 'ukr.net', 'wp.pl', 'o2.pl', 'onet.pl', 'interia.pl',
    'seznam.cz', 'centrum.cz', 'email.cz', 'terra.com', 'bol.com.br',
    'uol.com.br', 'qq.com', '163.com', '126.com', 'sina.com', 'sohu.com',
    'daum.net', 'naver.com', 'hanmail.net', 'korea.com', 'nate.com',
    'gawab.com',
]

def register(request):
    # Check if user is already authenticated
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            # User is already logged in, redirect to home
            return redirect('home')
        except Employer.DoesNotExist:
            # Session exists but user doesn't exist, clear session
            request.session.flush()
    
    if request.method == 'POST':
        try:
            # === FIX 1: Read from request.POST for standard HTML forms ===
            first_name = request.POST.get('firstName', '').strip()
            last_name = request.POST.get('lastName', '').strip()
            email = request.POST.get('email', '').strip().lower()
            password = request.POST.get('password')
            organization_name = request.POST.get('organizationName', '').strip()
            role = request.POST.get('role')

            errors = {}

            # --- Server-side Validation (No changes here) ---
            if not first_name:
                errors['firstName'] = "First Name is required."
            elif not re.fullmatch(r'^[a-zA-Z\s]*$', first_name):
                errors['firstName'] = "First Name cannot contain numbers or special characters."

            if last_name and not re.fullmatch(r'^[a-zA-Z\s]*$', last_name):
                errors['lastName'] = "Last Name cannot contain numbers or special characters."

            if not email:
                errors['email'] = "Business Email is required."
            elif not re.fullmatch(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
                errors['email'] = "Invalid email format."
            else:
                email_domain = email.split('@')[-1]
                if email_domain in FREE_EMAIL_DOMAINS:
                    errors['email'] = "Please use a business email address."
                elif Employer.objects.filter(email=email).exists():
                    errors['email'] = "This email is already registered."

            # Password validation
            if not password:
                errors['password'] = "Password is required."
            elif len(password) < 8:
                errors['password'] = "Password must be at least 8 characters long."
            elif not re.search(r'[A-Z]', password):
                errors['password'] = "Password must contain at least one uppercase letter."
            elif not re.search(r'[a-z]', password):
                errors['password'] = "Password must contain at least one lowercase letter."
            elif not re.search(r'[0-9]', password):
                errors['password'] = "Password must contain at least one number."
            elif not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
                errors['password'] = "Password must contain at least one special character."

            # Confirm password validation
            confirm_password = request.POST.get('confirmPassword')
            if not confirm_password:
                errors['confirmPassword'] = "Please confirm your password."
            elif password != confirm_password:
                errors['confirmPassword'] = "Passwords do not match."

            # Organization name validation
            if not organization_name:
                errors['organizationName'] = "Organization Name is required."
            elif len(organization_name) < 2:
                errors['organizationName'] = "Organization Name must be at least 2 characters long."

            # Role validation
            if not role:
                errors['role'] = "Please select your role."

            # === FIX 1 (cont.): Handle errors by redirecting with messages ===
            if errors:
                for key, value in errors.items():
                    messages.error(request, value)
                return redirect('/register/?flip=1')


            Employer.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                organization_name=organization_name,
                password=password,
                role=role
            )

            # ... (email sending logic remains the same) ...

            messages.success(request, "Registered successfully! Please sign in.")
            return redirect('/register/?flip=1')

        except Exception as e:
            print(f"Registration error: {e}")
            messages.error(request, 'An unexpected error occurred.')
            return redirect('/register/?flip=1')

    flipped = request.GET.get('flip') == '1'
    response = render(request, 'register.html', {'flipped': flipped})
    # Add cache prevention headers
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@csrf_exempt
def support_connect(request):
    """Create or append to a SupportTicket from live chat. Returns JSON { ticket_id, status }.

    POST JSON: { "message": "...", "sender": "email or name", "subject": "...", "ticket_id": "..." }
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    try:
        data = json.loads(request.body.decode('utf-8') or '{}')
    except Exception as e:
        logging.error('Failed to parse JSON in support_connect: %s', e)
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    message = data.get('message', '')
    sender = data.get('sender') or request.session.get('user_email') or data.get('user')
    subject = data.get('subject', 'Live Chat')
    provided_ticket_id = str(data.get('ticket_id') or '').strip()
    
    # Log the request for debugging
    logging.info('support_connect: sender=%s, subject=%s, provided_ticket_id=%s, message_length=%d, session_support_user=%s', 
                sender, subject, provided_ticket_id, len(message), request.session.get('support_user'))
    print(f"DEBUG: support_connect called with sender={sender}, subject={subject}, provided_ticket_id={provided_ticket_id}")

    # Reuse any active ticket for this sender (not resolved/closed)
    active_qs = SupportTicket.objects.filter(
        sender=sender,
        status__in=['open', 'assigned', 'in_progress']
    ).order_by('-created_at')

    # If client sent a ticket_id, prefer that when it's still active and belongs to sender
    open_ticket = None
    if provided_ticket_id:
        try:
            t = SupportTicket.objects.get(id=provided_ticket_id)
            if t.sender == sender and t.status in ['open', 'assigned', 'in_progress']:
                open_ticket = t
                logging.info('Found existing ticket %s for sender %s', provided_ticket_id, sender)
        except SupportTicket.DoesNotExist:
            logging.warning('Ticket %s not found for sender %s', provided_ticket_id, sender)
            open_ticket = None

    if not open_ticket:
        open_ticket = active_qs.first()
        if open_ticket:
            logging.info('Using most recent active ticket %s for sender %s', open_ticket.id, sender)

    if open_ticket:
        # Only persist a message if one was actually provided
        from .models import SupportMessage
        is_agent = bool(request.session.get('support_user'))
        role = 'agent' if is_agent else 'user'
        
        # Check if ticket ID message already exists
        ticket_id_msg_exists = SupportMessage.objects.filter(
            ticket=open_ticket,
            text__contains='Connected to support. Ticket ID:'
        ).exists()
        
        # Create ticket ID message if it doesn't exist
        if not ticket_id_msg_exists:
            try:
                SupportMessage.objects.create(
                    ticket=open_ticket,
                    sender='System',
                    role='assistant',
                    text=f'Connected to support. Ticket ID: {open_ticket.id}'
                )
                logging.info('Created ticket ID message for ticket %s', open_ticket.id)
            except Exception as e:
                logging.exception('Failed to create ticket ID message: %s', e)
        
        if message and str(message).strip():
            try:
                SupportMessage.objects.create(
                    ticket=open_ticket,
                    sender=sender or 'anonymous',
                    role=role,
                    text=message
                )
                logging.info('Created SupportMessage for ticket %s with role %s', open_ticket.id, role)
            except Exception as e:
                logging.exception('Failed to persist SupportMessage: %s', e)
        request.session['support_ticket_id'] = open_ticket.id
        request.session.modified = True
        print(f"DEBUG: Using existing ticket {open_ticket.id} for sender {sender}")
        return JsonResponse({'ticket_id': open_ticket.id, 'status': open_ticket.status})

    # If no active ticket, create a new one
    is_agent = bool(request.session.get('support_user'))
    init_role = 'agent' if is_agent else 'user'
    try:
        ticket = SupportTicket.objects.create(
            source='livechat',
            sender=sender or 'anonymous',
            subject=subject,
            message='',  # Keep empty, use SupportMessage instead
            status='open'
        )
        logging.info('Created new ticket %s for sender %s with role %s', ticket.id, sender, init_role)
        print(f"DEBUG: Created new ticket {ticket.id} for sender {sender}")
    except Exception as e:
        logging.exception('Failed to create SupportTicket: %s', e)
        return JsonResponse({'error': 'Failed to create ticket'}, status=500)
        
    from .models import SupportMessage
    
    # Always create ticket ID message for new tickets
    try:
        SupportMessage.objects.create(
            ticket=ticket,
            sender='System',
            role='assistant',
            text=f'Connected to support. Ticket ID: {ticket.id}'
        )
        logging.info('Created ticket ID message for new ticket %s', ticket.id)
    except Exception as e:
        logging.exception('Failed to create ticket ID message for new ticket: %s', e)
    
    if message and str(message).strip():
        try:
            SupportMessage.objects.create(
                ticket=ticket,
                sender=sender or 'anonymous',
                role=init_role,
                text=message
            )
            logging.info('Created SupportMessage for new ticket %s', ticket.id)
        except Exception as e:
            logging.exception('Failed to persist SupportMessage: %s', e)
    request.session['support_ticket_id'] = ticket.id
    request.session.modified = True
    print(f"DEBUG: Returning ticket_id={ticket.id}, status={ticket.status}")
    return JsonResponse({'ticket_id': ticket.id, 'status': ticket.status})


@csrf_exempt
def support_ticket_messages(request, ticket_id):
    """GET -> return messages list for ticket; POST -> append a message to ticket.

    Messages are stored in the ticket.message text field using lines of the form:
      [ISO_TS] sender|role: text
    The role token is optional; when missing we fall back to heuristics.
    """
    try:
        ticket = SupportTicket.objects.get(id=ticket_id)
    except SupportTicket.DoesNotExist:
        logging.warning('Ticket %s not found', ticket_id)
        return JsonResponse({'error': 'Ticket not found'}, status=404)
    
    # Check access permissions
    user_role = request.session.get('support_user_role')
    user_id = request.session.get('support_user_id')
    user_email = request.session.get('user_email')
    
    # Log access attempt
    logging.info('support_ticket_messages: ticket_id=%s, user_role=%s, user_id=%s, user_email=%s, method=%s', 
                ticket_id, user_role, user_id, user_email, request.method)
    
    # Only allow access if:
    # 1. User is head/admin (can see all tickets)
    # 2. User is agent and ticket is assigned to them
    # 3. User is the ticket sender (for customer access)
    if user_role == 'head':
        pass  # Head can access all tickets
    elif user_role == 'agent':
        if not ticket.assigned_to_id or ticket.assigned_to_id != user_id:
            logging.warning('Agent %s denied access to ticket %s (assigned to %s)', user_id, ticket_id, ticket.assigned_to_id)
            return JsonResponse({'error': 'Access denied. Ticket not assigned to you.'}, status=403)
    elif user_email and ticket.sender and user_email.lower() == str(ticket.sender).lower():
        pass  # Customer can access their own ticket
    else:
        logging.warning('Unauthorized access attempt to ticket %s by user_email=%s, ticket_sender=%s', 
                       ticket_id, user_email, ticket.sender)
        return JsonResponse({'error': 'Authentication required'}, status=401)

    if request.method == 'GET':
        # Prefer persistent SupportMessage rows when available
        msgs_qs = ticket.messages.all().order_by('created_at')
        messages = []
        if msgs_qs.exists():
            for m in msgs_qs:
                messages.append({'sender': m.sender, 'text': m.text, 'created_at': m.created_at.isoformat(), 'role': m.role})
        else:
            # Legacy: parse the ticket.message text blob (migration compatibility)
            raw = ticket.message or ''
            lines = [l for l in raw.splitlines() if l.strip()]
            for l in lines:
                try:
                    if l.startswith('['):
                        ts_end = l.find(']')
                        ts = l[1:ts_end]
                        rest = l[ts_end+1:].strip()
                    else:
                        ts = ''
                        rest = l

                    if ': ' in rest:
                        sender_part, text = rest.split(': ', 1)
                        if '|' in sender_part:
                            sender, role = [p.strip() for p in sender_part.split('|', 1)]
                            try:
                                if ticket.sender and sender and sender.lower() == str(ticket.sender).lower():
                                    role = 'user'
                            except Exception:
                                pass
                        else:
                            sender = sender_part.strip()
                            role = 'user' if (sender and (ticket.sender and sender.lower() == str(ticket.sender).lower() or '@' in sender)) else 'agent'
                    else:
                        sender = ''
                        text = rest
                        role = 'user'

                    messages.append({'sender': sender, 'text': text, 'created_at': ts, 'role': role})
                except Exception:
                    messages.append({'sender': '', 'text': l, 'created_at': '', 'role': 'user'})

        return JsonResponse({'messages': messages, 'ticket_sender': ticket.sender})

    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8') or '{}')
        except Exception as e:
            logging.error('Failed to parse JSON in support_ticket_messages POST: %s', e)
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

        text = data.get('text') or data.get('message')
        
        # Determine role based on current user session AND whether they're accessing via support portal
        # Priority: explicit role from client > session support_user_role > default to 'user'
        current_user_role = request.session.get('support_user_role')
        is_support_portal_session = request.session.get('support_user') is not None
        
        # If client explicitly provides role and sender, respect it (for regular users via live chat)
        if data.get('role') and data.get('sender'):
            client_role = str(data.get('role')).lower()
            if client_role in ('user', 'agent'):
                role = client_role
                logging.info('Using client-provided role: %s', role)
            else:
                role = 'user' if not is_support_portal_session else 'agent'
        elif current_user_role in ('head', 'agent') and is_support_portal_session:
            # Only treat as agent if they have both support_user_role AND support_user session
            role = 'agent'
        else:
            # Default to user for regular customers
            role = 'user'
            
        # Enhanced logging
        logging.info('support_ticket_messages POST - ticket_id=%s, current_user_role=%s, is_support_portal=%s, final_role=%s, session_support_user=%s, session_user_email=%s', 
                    ticket_id, current_user_role, is_support_portal_session, role, request.session.get('support_user'), request.session.get('user_email'))

        # Determine sender preference: prefer explicit data sender; if missing use session values
        if data.get('sender'):
            sender = data.get('sender')
        else:
            # if role is agent prefer support_user session, otherwise prefer user_email
            sender = (request.session.get('support_user') if role == 'agent' else request.session.get('user_email')) or 'anonymous'

        logging.info('support_ticket_messages POST ticket=%s sender=%s text_length=%d', 
                    ticket_id, sender, len(text) if text else 0)

        if not text or not text.strip():
            return JsonResponse({'error': 'No message provided'}, status=400)

        # Create persistent SupportMessage row
        try:
            SupportMessage.objects.create(ticket=ticket, sender=sender, role=role, text=text.strip())
            logging.info('Successfully created SupportMessage for ticket %s', ticket_id)
        except Exception as e:
            logging.exception('Failed to persist SupportMessage: %s', e)
            # Fallback to append to the legacy blob
            try:
                ticket.message = (ticket.message or '') + f"\n[{timezone.now().isoformat()}] {sender}|{role}: {text}"
                ticket.save()
                logging.info('Fallback: appended message to ticket.message field')
            except Exception as e2:
                logging.exception('Failed to save message to ticket.message field: %s', e2)
                return JsonResponse({'error': 'Failed to save message'}, status=500)

        return JsonResponse({'status': 'ok'})


@csrf_exempt
def debug_live_chat(request):
    """Debug endpoint to help troubleshoot live chat issues"""
    if request.method != 'GET':
        return JsonResponse({'error': 'GET required'}, status=405)
    
    ticket_id = request.GET.get('ticket_id')
    if not ticket_id:
        return JsonResponse({'error': 'ticket_id parameter required'}, status=400)
    
    try:
        ticket = SupportTicket.objects.get(id=ticket_id)
    except SupportTicket.DoesNotExist:
        return JsonResponse({'error': 'Ticket not found'}, status=404)
    
    # Get all messages for this ticket
    messages = ticket.messages.all().order_by('created_at')
    message_list = []
    for msg in messages:
        message_list.append({
            'id': msg.id,
            'sender': msg.sender,
            'role': msg.role,
            'text': msg.text[:100] + '...' if len(msg.text) > 100 else msg.text,
            'created_at': msg.created_at.isoformat()
        })
    
    return JsonResponse({
        'ticket_id': ticket.id,
        'ticket_status': ticket.status,
        'ticket_sender': ticket.sender,
        'assigned_to': ticket.assigned_to.name if ticket.assigned_to else None,
        'message_count': messages.count(),
        'messages': message_list,
        'session_info': {
            'user_email': request.session.get('user_email'),
            'support_user': request.session.get('support_user'),
            'support_user_role': request.session.get('support_user_role'),
            'support_user_id': request.session.get('support_user_id'),
        }
    })


@csrf_exempt
def chatbot_api(request):
    """Database-backed chatbot API.

    POST JSON: { "message": "..." }
    Response JSON: { "reply": "...", "history": [ {role,text}, ... ] }
    """
    print(f"DEBUG: chatbot_api called with method {request.method}")
    
    try:
        if request.method != 'POST':
            return JsonResponse({'error': 'POST required'}, status=405)

        data = json.loads(request.body.decode('utf-8') or '{}')

        # Get user email from session
        user_email = request.session.get('user_email') or request.session.get('email') or 'anonymous'
        
        # Get or create conversation
        conversation, created = ChatConversation.objects.get_or_create(
            user_email=user_email,
            chat_type='assistant',
            defaults={'is_active': True}
        )

        # Support a clear action: { action: 'clear' }
        action = data.get('action')
        if action == 'clear':
            # Clear all messages for this conversation
            conversation.messages.all().delete()
            return JsonResponse({'status': 'cleared'})

        message = data.get('message', '').strip()
        print(f"DEBUG: chatbot_api received message: '{message}'")

        if not message:
            return JsonResponse({'error': 'Message required'}, status=400)

        # Save user message to database
        user_msg = ChatMessage.objects.create(
            conversation=conversation,
            role='user',
            text=message,
            sender=user_email
        )

        # Simple rule-based replies (mirror of front-end rules)
        txt = message.lower()
        # Try to find a friendly name for the logged-in user for personalization
        user_name = None
        try:
            if user_email and user_email != 'anonymous':
                try:
                    emp = Employer.objects.filter(email__iexact=user_email).first()
                    if emp and getattr(emp, 'first_name', None):
                        user_name = emp.first_name.strip()
                except Exception:
                    user_name = None
        except Exception:
            user_name = None

        display_name = user_name or ''

        if re.search(r'hello|hi|hey|good (morning|afternoon|evening)', txt):
            if display_name:
                reply = f"Hi {display_name}! I can help with assessments, interview setup, account settings, and plan info. How can I help you today?"
            else:
                reply = "Hello! I can help with assessments, interview setup, account settings, and plan info. How can I help you today?"
        elif re.search(r'assessment|assessments|create assignment|new assignment', txt):
            reply = "To create an assessment, use the 'Assessments' section. For quick creation click 'New Assignment' in the main menu. Do you want steps for automatic or manual assignment?"
        # explicit rule for question library queries
        elif re.search(r'question library|question_lib|question(s)?\b|library\b', txt):
            reply = "The Question Library contains curated questions across topics — open 'Question Library' from the Assessment menu to browse categories, add, or import questions. Do you want help finding a specific topic?"
        # explicit rule for interview-related queries
        elif re.search(r'interview|interviews|live interview|managetask|manage task|candidate preview', txt):
            reply = "The Interview section covers Live Interviews and task management. Use 'Live Interview' to run interviews and 'Manage Task' to review or assign interview tasks. Would you like steps to start a live interview?"
        elif re.search(r'automatic|auto', txt):
            reply = "Automatic assignment creates tests using predefined templates and rules — it is quick for large candidate sets. Use the 'Automatic' option in New Assignment."
        elif re.search(r'manual|custom', txt):
            reply = "Manual lets you pick questions and configure time/attempts. It lands you on the assignment editor where you can fine-tune each question."
        elif re.search(r'plan|upgrade|pricing|check plan', txt):
            reply = "Open 'Check Plan' or 'Upgrade Plan' links in the header to view current plan features and upgrade options."
        elif re.search(r'login|otp|password|reset', txt):
            reply = "If you're having trouble logging in, try the 'Forgot Password' flow or check your email for the OTP; contact support if issues persist."
        elif re.search(r'support|help|contact', txt):
            reply = "You can email support at support@nex.com or describe your issue here and I'll try to help with next steps."
        elif re.search(r'thanks|thank you|thx', txt):
            reply = "You're welcome — happy to help!"
        else:
            reply = "I don't have a specific answer for that yet — try asking about assessments, account settings, or plans. You can also contact support at support@nex.com."

        # Save assistant reply to database
        assistant_msg = ChatMessage.objects.create(
            conversation=conversation,
            role='assistant',
            text=reply,
            sender='Assistant'
        )

        # Update conversation timestamp
        conversation.save()

        # Get all messages for history
        messages = conversation.messages.all()
        history = []
        for msg in messages:
            history.append({
                'role': msg.role,
                'text': msg.text,
                'sender': msg.sender,
                'created_at': msg.created_at.isoformat()
            })

        print(f"DEBUG: chatbot_api sending reply: '{reply}'")
        return JsonResponse({'reply': reply, 'history': history})
    except Exception as e:
        print(f"DEBUG: chatbot_api error: {e}")
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
def load_chat_history(request):
    """Load chat history from database for a user"""
    try:
        if request.method != 'GET':
            return JsonResponse({'error': 'GET required'}, status=405)

        # Get user email from session
        user_email = request.session.get('user_email') or request.session.get('email') or 'anonymous'
        
        # Get conversation for assistant chat
        try:
            conversation = ChatConversation.objects.get(
                user_email=user_email,
                chat_type='assistant',
                is_active=True
            )
            messages = conversation.messages.all()
            history = []
            for msg in messages:
                history.append({
                    'role': msg.role,
                    'text': msg.text,
                    'sender': msg.sender,
                    'created_at': msg.created_at.isoformat(),
                    'ts': msg.created_at.timestamp() * 1000  # JavaScript timestamp
                })
            
            return JsonResponse({'history': history, 'conversation_id': conversation.id})
        except ChatConversation.DoesNotExist:
            # No conversation exists yet, return empty history
            return JsonResponse({'history': [], 'conversation_id': None})
            
    except Exception as e:
        print(f"DEBUG: load_chat_history error: {e}")
        return JsonResponse({'error': str(e)}, status=500)


# --- Support team minimal admin ---
SUPPORT_DATA_FILE = pathlib.Path(__file__).resolve().parent.parent / 'support_tickets.json'

def _load_tickets():
    try:
        if not SUPPORT_DATA_FILE.exists():
            return []
        return json.loads(SUPPORT_DATA_FILE.read_text(encoding='utf-8') or '[]')
    except Exception:
        return []

def _save_tickets(tickets):
    try:
        SUPPORT_DATA_FILE.write_text(json.dumps(tickets, indent=2), encoding='utf-8')
        return True
    except Exception:
        return False

def _format_local_time(dt):
    """Helper function to format datetime in local timezone"""
    try:
        from django.utils import timezone
        local_tz = timezone.get_current_timezone()
        local_time = dt.astimezone(local_tz)
        return local_time.strftime('%d %b %Y %H:%M')
    except Exception:
        # Fallback to original time if timezone conversion fails
        return dt.strftime('%d %b %Y %H:%M')

def support_login(request):
    # --- Ensure default admin exists ---
    from .models import SupportUser
    DEFAULT_ADMIN_EMAIL = 'saipratap65@gmail.com'
    DEFAULT_ADMIN_PASSWORD = 'Sai@2002'
    
    # Check if admin exists (including soft-deleted ones)
    admin_user = SupportUser.objects.filter(email=DEFAULT_ADMIN_EMAIL).first()
    if not admin_user:
        # Create new admin if doesn't exist
        SupportUser.objects.create(
            name='Admin',
            email=DEFAULT_ADMIN_EMAIL,
            password=DEFAULT_ADMIN_PASSWORD,  # Store plain text password
            role='head',
            is_active=True
        )
    elif not admin_user.is_active:
        # Reactivate admin if soft-deleted
        admin_user.is_active = True
        admin_user.password = DEFAULT_ADMIN_PASSWORD  # Reset password to plain text
        admin_user.save()

    if request.method == 'POST':
        form_type = request.POST.get('form_type')
        
        if form_type == 'register':
            # Handle registration request - agents can request access
            name = request.POST.get('name')
            email = request.POST.get('email')
            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')
            role = request.POST.get('role', 'agent')  # Default to agent
            
            if password != confirm_password:
                return render(request, 'support_login.html', {
                    'error': 'Passwords do not match',
                    'show_register': True
                })
            
            # Check if user already exists in SupportUser
            from .models import SupportUser, SupportUserRequest
            if SupportUser.objects.filter(email=email).exists():
                return render(request, 'support_login.html', {
                    'error': 'User with this email already exists. Please login instead.',
                    'show_login': True
                })
            
            # Check if there's already a pending request
            if SupportUserRequest.objects.filter(email=email, status='pending').exists():
                return render(request, 'support_login.html', {
                    'error': 'A request with this email is already pending approval.',
                    'show_login': True
                })
            
            # Check if this is the first user (make them head automatically)
            is_first_user = SupportUser.objects.count() == 0
            
            if is_first_user:
                # First user becomes head automatically
                try:
                    support_user = SupportUser.objects.create(
                        name=name,
                        email=email,
                        password=password,  # Store plain text password
                        role='head'
                    )
                    return render(request, 'support_login.html', {
                        'success': f'Welcome! You are the first admin user. Please login with your credentials.',
                        'show_login': True
                    })
                except Exception as e:
                    return render(request, 'support_login.html', {
                        'error': 'Registration failed. Please try again.',
                        'show_register': True
                    })
            else:
                # Create a request for approval
                try:
                    SupportUserRequest.objects.create(
                        name=name,
                        email=email,
                        password=password,  # Store plain text password
                        role=role
                    )
                    return render(request, 'support_login.html', {
                        'success': f'Your request has been submitted for approval. You will be notified once approved.',
                        'show_login': True
                    })
                except Exception as e:
                    return render(request, 'support_login.html', {
                        'error': 'Request submission failed. Please try again.',
                        'show_register': True
                    })
        
        else:
            # Handle login
            email = request.POST.get('email')
            password = request.POST.get('password')
            
            from .models import SupportUser
            try:
                support_user = SupportUser.objects.get(email=email, is_active=True)
                
                # Check plain text password
                if password == support_user.password:
                    from .agent_activity_middleware import AgentSessionManager
                    
                    # Use the new session management system
                    AgentSessionManager.login_agent(support_user, request)
                    
                    request.session['is_support'] = True
                    request.session['support_user'] = support_user.name
                    request.session['support_user_email'] = support_user.email
                    request.session['support_user_role'] = support_user.role
                    request.session['support_user_id'] = support_user.id
                    return redirect('support_tickets')
                else:
                    return render(request, 'support_login.html', {
                        'error': 'Invalid email or password',
                        'show_login': True
                    })
            except SupportUser.DoesNotExist:
                return render(request, 'support_login.html', {'error': 'Invalid credentials'})
    
    return render(request, 'support_login.html', {})

def support_logout(request):
    # Use the new session management system
    support_user_id = request.session.get('support_user_id')
    if support_user_id:
        try:
            from .models import SupportUser
            from .agent_activity_middleware import AgentSessionManager
            agent = SupportUser.objects.get(id=support_user_id)
            AgentSessionManager.logout_agent(agent)
        except SupportUser.DoesNotExist:
            pass
    
    request.session.pop('is_support', None)
    request.session.pop('support_user', None)
    request.session.pop('support_user_email', None)
    request.session.pop('support_user_role', None)
    request.session.pop('support_user_id', None)
    return redirect('support_login')

def support_tickets(request):
    if not request.session.get('is_support'):
        return redirect('support_login')
    
    from .models import SupportUser, SupportTicket, SupportUserRequest
    user_role = request.session.get('support_user_role')
    user_id = request.session.get('support_user_id')
    
    # Filter tickets based on user role
    if user_role == 'head':
        # Head/Admin can see all tickets
        tickets_qs = SupportTicket.objects.all().order_by('-created_at')
    else:
        # Agents can only see tickets assigned to them
        tickets_qs = SupportTicket.objects.filter(assigned_to_id=user_id).order_by('-created_at')
    
    # Convert to list of dicts and enrich with assigned agent name
    tickets_list = list(tickets_qs.values('id', 'sender', 'subject', 'message', 'status', 'created_at', 'resolved_at', 'assigned_to_id'))
    # Build a map of agent id -> name for quick lookup
    assigned_ids = [t['assigned_to_id'] for t in tickets_list if t.get('assigned_to_id')]
    agent_name_by_id = {}
    if assigned_ids:
        for su in SupportUser.objects.filter(id__in=assigned_ids).only('id', 'name'):
            agent_name_by_id[su.id] = su.name
    for t in tickets_list:
        aid = t.get('assigned_to_id')
        t['assigned_to_name'] = agent_name_by_id.get(aid) if aid else None
    
    # Get all support users for assignment dropdown (only for head)
    support_users = []
    pending_requests = []
    if user_role == 'head':
        from django.utils import timezone
        support_users = list(SupportUser.objects.filter(role='agent', is_active=True).values('id', 'name', 'email'))
        # Get pending support user requests with local timezone
        pending_requests_raw = SupportUserRequest.objects.filter(status='pending').order_by('-requested_at')
        pending_requests = []
        for req in pending_requests_raw:
            pending_requests.append({
                'id': req.id,
                'name': req.name,
                'email': req.email,
                'role': req.role,
                'requested_at': _format_local_time(req.requested_at)
            })
    
    # Get current support user object for profile display
    support_user_obj = None
    if user_id:
        try:
            support_user_obj = SupportUser.objects.get(id=user_id)
        except SupportUser.DoesNotExist:
            pass
    
    return render(request, 'support_tickets.html', {
        'tickets': tickets_list,
        'support_user': support_user_obj or request.session.get('support_user'),
        'user_role': user_role,
        'support_users': support_users,
        'pending_requests': pending_requests
    })

@csrf_exempt
def support_tickets_api(request):
    """API endpoint to get tickets list for auto-refresh"""
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'Authentication required'}, status=403)
    
    from .models import SupportUser, SupportTicket
    user_role = request.session.get('support_user_role')
    user_id = request.session.get('support_user_id')
    
    # Filter tickets based on user role
    if user_role == 'head':
        # Head/Admin can see all tickets
        tickets_qs = SupportTicket.objects.all().order_by('-created_at')
    else:
        # Agents can only see tickets assigned to them
        tickets_qs = SupportTicket.objects.filter(assigned_to_id=user_id).order_by('-created_at')
    
    # Convert to list of dicts and enrich with assigned agent name
    tickets_list = list(tickets_qs.values('id', 'sender', 'subject', 'message', 'status', 'created_at', 'resolved_at', 'assigned_to_id'))
    # Build a map of agent id -> name for quick lookup
    assigned_ids = [t['assigned_to_id'] for t in tickets_list if t.get('assigned_to_id')]
    agent_name_by_id = {}
    if assigned_ids:
        for su in SupportUser.objects.filter(id__in=assigned_ids).only('id', 'name'):
            agent_name_by_id[su.id] = su.name
    for t in tickets_list:
        aid = t.get('assigned_to_id')
        t['assigned_to_name'] = agent_name_by_id.get(aid) if aid else None
    
    response = JsonResponse({
        'tickets': tickets_list,
        'user_role': user_role
    })
    
    # Add cache-busting headers to ensure fresh data
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    
    return response

def support_assign_ticket(request, ticket_id):
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'auth required'}, status=403)
    
    # Only head/admin can assign tickets
    if request.session.get('support_user_role') != 'head':
        return JsonResponse({'error': 'Only Head/Admin can assign tickets'}, status=403)
    
    if request.method == 'POST':
        try:
            from .models import SupportTicket, SupportUser, SupportMessage
            ticket = SupportTicket.objects.get(id=ticket_id)
            assigned_to_id = request.POST.get('assigned_to')
            
            if assigned_to_id:
                assigned_to = SupportUser.objects.get(id=assigned_to_id)
                ticket.assigned_to = assigned_to
                ticket.assigned_by_id = request.session.get('support_user_id')
                ticket.assigned_at = timezone.now()
                ticket.status = 'assigned'
                ticket.save()
                
                # Add a system message about assignment
                SupportMessage.objects.create(
                    ticket=ticket,
                    sender='System',
                    role='user',
                    text=f'Ticket assigned to {assigned_to.name}'
                )
                
                return JsonResponse({'success': f'Ticket assigned to {assigned_to.name}'})
            else:
                return JsonResponse({'error': 'Please select an agent'}, status=400)
                
        except SupportTicket.DoesNotExist:
            return JsonResponse({'error': 'Ticket not found'}, status=404)
        except SupportUser.DoesNotExist:
            return JsonResponse({'error': 'Agent not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': 'Assignment failed'}, status=500)
    
    return JsonResponse({'error': 'POST required'}, status=405)

def support_resolve_ticket(request, ticket_id):
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'auth required'}, status=403)
    try:
        ticket = SupportTicket.objects.get(id=ticket_id)
    except SupportTicket.DoesNotExist:
        return JsonResponse({'error': 'ticket not found'}, status=404)

    ticket.status = 'resolved'
    ticket.resolved_by = request.session.get('support_user')
    ticket.resolved_at = timezone.now()
    ticket.save()
    # Add a final message to the ticket chat
    from .models import SupportMessage
    SupportMessage.objects.create(
        ticket=ticket,
        sender='System',
        role='user',
        text='Your ticket is closed.'
    )
    return redirect('support_tickets')


@csrf_exempt
def support_approve_request(request, request_id):
    """Approve a support user request"""
    if not request.session.get('is_support'):
        return redirect('support_login')
    
    # Check if current user is head/admin
    if request.session.get('support_user_role') != 'head':
        return JsonResponse({'error': 'Only Head/Admin users can approve requests'}, status=403)
    
    try:
        from .models import SupportUserRequest, SupportUser
        user_request = SupportUserRequest.objects.get(id=request_id, status='pending')
        
        # Create the support user with plain text password
        support_user = SupportUser.objects.create(
            name=user_request.name,
            email=user_request.email,
            password=user_request.password,  # Store plain text password
            role=user_request.role,
            created_by_id=request.session.get('support_user_id')
        )
        
        # Update the request status
        user_request.status = 'approved'
        user_request.reviewed_at = timezone.now()
        user_request.reviewed_by_id = request.session.get('support_user_id')
        user_request.save()
        
        return JsonResponse({'success': f'User {support_user.name} has been approved and can now login.'})
        
    except SupportUserRequest.DoesNotExist:
        return JsonResponse({'error': 'Request not found or already processed'}, status=404)
    except Exception as e:
        return JsonResponse({'error': 'Failed to approve request'}, status=500)


@csrf_exempt
def support_reject_request(request, request_id):
    """Reject a support user request"""
    if not request.session.get('is_support'):
        return redirect('support_login')
    
    # Check if current user is head/admin
    if request.session.get('support_user_role') != 'head':
        return JsonResponse({'error': 'Only Head/Admin users can reject requests'}, status=403)
    
    try:
        from .models import SupportUserRequest
        user_request = SupportUserRequest.objects.get(id=request_id, status='pending')
        
        # Update the request status
        user_request.status = 'rejected'
        user_request.reviewed_at = timezone.now()
        user_request.reviewed_by_id = request.session.get('support_user_id')
        user_request.notes = request.POST.get('notes', '')
        user_request.save()
        
        return JsonResponse({'success': f'Request from {user_request.name} has been rejected.'})
        
    except SupportUserRequest.DoesNotExist:
        return JsonResponse({'error': 'Request not found or already processed'}, status=404)
    except Exception as e:
        return JsonResponse({'error': 'Failed to reject request'}, status=500)

@csrf_exempt
def support_pending_requests(request):
    """API endpoint to get list of pending support user requests"""
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'auth required'}, status=403)
    
    if request.session.get('support_user_role') != 'head':
        return JsonResponse({'error': 'admin required'}, status=403)
    
    try:
        from .models import SupportUserRequest
        
        requests = SupportUserRequest.objects.filter(status='pending').order_by('-requested_at')
        
        requests_data = []
        for req in requests:
            requests_data.append({
                'id': req.id,
                'name': req.name,
                'email': req.email,
                'role': req.role,
                'requested_at': _format_local_time(req.requested_at)
            })
        
        return JsonResponse({'requests': requests_data})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def support_approved_users(request):
    """API endpoint to get list of approved support users (excluding admin)"""
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'auth required'}, status=403)
    
    if request.session.get('support_user_role') != 'head':
        return JsonResponse({'error': 'admin required'}, status=403)
    
    try:
        from .models import SupportUser
        
        # Exclude admin users (role='head') from the approved users list
        users = SupportUser.objects.filter(is_active=True, role='agent').order_by('-created_at')
        
        users_data = []
        for user in users:
            users_data.append({
                'id': user.id,
                'name': user.name,
                'email': user.email,
                'role': user.role,
                'created_at': _format_local_time(user.created_at)
            })
        
        return JsonResponse({'users': users_data})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def support_delete_user(request, user_id):
    """API endpoint to delete an approved support user (admin users cannot be deleted)"""
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'auth required'}, status=403)
    
    if request.session.get('support_user_role') != 'head':
        return JsonResponse({'error': 'admin required'}, status=403)
    
    try:
        from .models import SupportUser
        user = SupportUser.objects.get(id=user_id, is_active=True)
        user_name = user.name
        
        # Prevent deletion of admin users
        if user.role == 'head':
            return JsonResponse({
                'error': f'Cannot delete admin user {user_name}. Admin users are protected.'
            }, status=400)
        
        # Check if user has any assigned tickets
        if user.assigned_tickets.exists():
            return JsonResponse({
                'error': f'Cannot delete {user_name}. User has assigned tickets. Please reassign or resolve them first.'
            }, status=400)
        
        # Soft delete by setting is_active to False
        user.is_active = False
        user.save()
        
        return JsonResponse({
            'success': f'User {user_name} has been deleted successfully.'
        })
    except SupportUser.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


# Agent Activity and Status Management API Endpoints

@csrf_exempt
def support_agent_status(request):
    """API endpoint to get agent status information"""
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'Authentication required'}, status=403)
    
    try:
        from .agent_activity_middleware import AgentSessionManager
        from .models import SupportUser
        
        support_user_id = request.session.get('support_user_id')
        if not support_user_id:
            return JsonResponse({'error': 'No active session'}, status=400)
        
        agent = SupportUser.objects.get(id=support_user_id)
        status_info = AgentSessionManager.get_agent_status(agent)
        
        return JsonResponse({
            'agent_id': agent.id,
            'agent_name': agent.name,
            'status': status_info['status'],
            'color': status_info['color'],
            'can_assign': status_info['can_assign'],
            'last_activity': agent.last_activity.isoformat() if agent.last_activity else None,
            'warning_time': status_info.get('warning_time')
        })
    except SupportUser.DoesNotExist:
        return JsonResponse({'error': 'Agent not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
def support_agents_list(request):
    """API endpoint to get list of all agents with their status"""
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'Authentication required'}, status=403)
    
    try:
        from .agent_activity_middleware import AgentSessionManager
        from .models import SupportUser
        
        agents = SupportUser.objects.filter(
            is_active=True,
            role='agent'  # Only show agents, not head/admin
        ).order_by('name')
        
        agents_data = []
        for agent in agents:
            status_info = AgentSessionManager.get_agent_status(agent)
            agents_data.append({
                'id': agent.id,
                'name': agent.name,
                'email': agent.email,
                'role': agent.role,
                'status': status_info['status'],
                'color': status_info['color'],
                'can_assign': status_info['can_assign'],
                'last_activity': agent.last_activity.isoformat() if agent.last_activity else None,
                'warning_time': status_info.get('warning_time')
            })
        
        return JsonResponse({'agents': agents_data})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
def support_update_activity(request):
    """API endpoint to update agent activity (called by JavaScript)"""
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'Authentication required'}, status=403)
    
    try:
        from .models import SupportUser
        from django.utils import timezone
        
        support_user_id = request.session.get('support_user_id')
        if not support_user_id:
            return JsonResponse({'error': 'No active session'}, status=400)
        
        agent = SupportUser.objects.get(id=support_user_id)
        
        # Update activity timestamp
        agent.last_activity = timezone.now()
        agent.is_online = True
        agent.save(update_fields=['last_activity', 'is_online'])
        
        return JsonResponse({'status': 'success'})
    except SupportUser.DoesNotExist:
        return JsonResponse({'error': 'Agent not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
def support_assign_ticket_with_status(request, ticket_id):
    """Enhanced ticket assignment that checks agent status"""
    if not request.session.get('is_support'):
        return JsonResponse({'error': 'Authentication required'}, status=403)
    
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)
    
    try:
        from .models import SupportTicket, SupportUser
        from .agent_activity_middleware import AgentSessionManager
        from django.utils import timezone
        import json
        
        data = json.loads(request.body)
        agent_id = data.get('agent_id')
        
        if not agent_id:
            return JsonResponse({'error': 'Agent ID required'}, status=400)
        
        # Get ticket
        try:
            ticket = SupportTicket.objects.get(id=ticket_id)
        except SupportTicket.DoesNotExist:
            return JsonResponse({'error': 'Ticket not found'}, status=404)
        
        # Get agent and check status
        try:
            agent = SupportUser.objects.get(id=agent_id, is_active=True)
        except SupportUser.DoesNotExist:
            return JsonResponse({'error': 'Agent not found'}, status=404)
        
        # Check if agent can be assigned (is online and session valid)
        status_info = AgentSessionManager.get_agent_status(agent)
        if not status_info['can_assign']:
            return JsonResponse({
                'error': f'Cannot assign ticket to {agent.name}. Agent is {status_info["status"]}.'
            }, status=400)
        
        # Assign ticket
        ticket.assigned_to = agent
        ticket.assigned_at = timezone.now()
        ticket.assigned_by = SupportUser.objects.get(id=request.session.get('support_user_id'))
        ticket.status = 'assigned'
        ticket.save()
        
        return JsonResponse({
            'success': f'Ticket assigned to {agent.name}',
            'agent_status': status_info['status'],
            'agent_color': status_info['color']
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@never_cache
def login(request):
    # Check if user is already authenticated
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            # User is already logged in, redirect to home
            response = redirect('home')
            response['X-Auth-Status'] = 'authenticated'
            return response
        except Employer.DoesNotExist:
            # Session exists but user doesn't exist, clear session
            request.session.flush()
    
    if request.method == 'POST':
        try:
            email = request.POST.get('email', '').strip().lower()
            password = request.POST.get('password')

            try:
                employer = Employer.objects.get(email=email)
            except Employer.DoesNotExist:
                messages.error(request, 'Invalid email or password.')
                return redirect('login')

            now = timezone.now()

            if employer.account_blocked_until and now < employer.account_blocked_until:
                messages.error(request, 'This account is temporarily blocked.')
                return redirect('login')

            if password == employer.password:
                employer.failed_login_attempts = 0
                employer.failed_otp_attempts = 0
                # === FIX 2: Clear old session keys before starting a new login ===
                if 'reset_email' in request.session:
                    del request.session['reset_email']
                if 'reset_verified' in request.session:
                    del request.session['reset_verified']
                # === END FIX 2 ===

                # Check if account is blocked from OTP generation before generating/sending OTP
                if employer.otp_blocked_until and now < employer.otp_blocked_until:
                    messages.error(request, 'Account is temporarily blocked from OTP generation. Please wait.')
                    employer.save() # Ensure any failed login attempts are saved
                    return redirect('login') # Stay on login or redirect to an info page if appropriate

                employer.generate_login_otp() # Generate OTP only if not blocked
                try:
                    send_mail(
                        'Your Two-Step Verification Code',
                        f"Hi {employer.first_name},\n\nYour login verification code is: {employer.login_otp}",
                        settings.DEFAULT_FROM_EMAIL,
                        [email]
                    )
                except (BadHeaderError, SMTPException) as e:
                    print(f"OTP email sending failed for {email}: {e}")
                    messages.warning(request, "Could not send OTP email. Please try resending.")
                employer.save() # Save after OTP generation/sending attempt

                request.session['user_id'] = employer.id
                request.session['verification_email'] = employer.email

                messages.info(request, 'Please check your email for the OTP.')
                response = redirect('verify_login_otp')
                response['X-Auth-Status'] = 'pending_otp'
                return response
            else:
                employer.failed_login_attempts += 1
                if employer.failed_login_attempts >= 3:
                    employer.account_blocked_until = now + timedelta(hours=24)
                    messages.error(request, 'Your account is now blocked for 24 hours.')
                else:
                    remaining = 3 - employer.failed_login_attempts
                    messages.error(request, f'Invalid email or password. You have {remaining} attempts remaining.')
                employer.save()
                return redirect('login')
        except Exception as e:
            print(f"Login error: {e}")
            messages.error(request, 'An unexpected error occurred during login.')
            return redirect('login')

    response = render(request, 'login.html', {'flipped': False})
    # Add cache prevention headers
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    response['X-Auth-Status'] = 'unauthenticated'
    return response


@never_cache
def verify_login_otp(request):
    # Check if user is already authenticated
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            # User is already logged in, redirect to home
            return redirect('home')
        except Employer.DoesNotExist:
            # Session exists but user doesn't exist, clear session
            request.session.flush()
    
    email = request.session.get('verification_email')
    if not email:
        return redirect('login')
    try:
        employer = Employer.objects.get(email=email)
    except Employer.DoesNotExist:
        messages.error(request, 'User not found.')
        return redirect('login')

    if request.method == 'POST':
        otp = request.POST.get('otp', '').strip()
        now = timezone.now()

        # Keep these prints for now, they will work correctly after the fix
        print("--- OTP Verification Debug ---")
        print(f"Timezone Now              : {now}")
        print(f"OTP Expiry From DB        : {employer.login_otp_expiry_timestamp}")
        print(f"Is Expiry > Now?          : {employer.login_otp_expiry_timestamp > now}")
        print(f"OTP From Form (type {type(otp)}): '{otp}'")
        print(f"OTP From DB (type {type(employer.login_otp)}): '{employer.login_otp}'")
        print(f"Are OTPs equal?           : {str(employer.login_otp) == otp}")
        print("--------------------------")

        if employer.otp_blocked_until and now < employer.otp_blocked_until:
            messages.error(request, 'Account is blocked for 30 minutes.')
            return render(request, 'verify.html', {'employer': employer})

        if str(employer.login_otp) == otp and employer.login_otp_expiry_timestamp and employer.login_otp_expiry_timestamp > now:
            employer.failed_otp_attempts = 0
            employer.login_otp = None
            employer.login_otp_expiry_timestamp = None
            employer.last_login_timestamp = now
            employer.save()

            request.session['user_email'] = employer.email # Set final session key
            del request.session['verification_email']
            messages.success(request, 'Login successful!')
            # Stay on OTP page and open home in new tab via JavaScript
            response = render(request, 'verify.html', {
                'employer': employer,
                'otp_expiry_timestamp': employer.login_otp_expiry_timestamp.isoformat() if employer.login_otp_expiry_timestamp else None,
                'login_successful': True  # Flag to trigger new tab opening
            })
            response['X-Auth-Status'] = 'authenticated'
            response['X-Session-ID'] = request.session.session_key
            response['Cache-Control'] = 'no-cache, no-store, must-revalidate, private'
            response['Pragma'] = 'no-cache'
            response['Expires'] = '0'
            return response
        else:
            employer.failed_otp_attempts += 1
            if employer.failed_otp_attempts >= 3:
                employer.otp_blocked_until = now + timedelta(minutes=30)
                messages.error(request, 'Account blocked for 30 minutes.')
            else:
                remaining = 3 - employer.failed_otp_attempts
                messages.error(request, f'Invalid or expired OTP. You have {remaining} attempts remaining.')
            employer.save()

    context = {
        'otp_expiry_timestamp': employer.login_otp_expiry_timestamp.isoformat() if employer.login_otp_expiry_timestamp else None
    }
    return render(request, 'verify.html', context)


@never_cache
def resend_login_otp(request):
    # Check if user is already authenticated
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            # User is already logged in, redirect to home
            return redirect('home')
        except Employer.DoesNotExist:
            # Session exists but user doesn't exist, clear session
            request.session.flush()
    
    email = request.session.get('verification_email')
    if not email: return redirect('login')
    try:
        employer = Employer.objects.get(email=email)
    except Employer.DoesNotExist:
        messages.error(request, 'User not found.')
        return redirect('login')

    now = timezone.now()
    if employer.otp_blocked_until and now < employer.otp_blocked_until:
        messages.error(request, 'You cannot resend OTP while your account is temporarily blocked.')
        return redirect('verify_login_otp')

    employer.generate_login_otp() # Generate OTP only if not blocked
    subject = 'Your New Verification Code'
    message_body = f"Your new login verification code is: {employer.login_otp}"
    try:
        send_mail(subject, message_body, settings.DEFAULT_FROM_EMAIL, [email])
        messages.success(request, 'A new OTP has been sent to your email.')
    except (BadHeaderError, SMTPException) as e:
        print(f"Resend OTP email failed for {email}: {e}")
        messages.warning(request, "Failed to send new OTP. Please try again.")
    employer.save() # Save after OTP generation/sending attempt
    return redirect('verify_login_otp')


def forgot_password(request):
    # Check if user is already authenticated
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            # User is already logged in, redirect to home
            return redirect('home')
        except Employer.DoesNotExist:
            # Session exists but user doesn't exist, clear session
            request.session.flush()
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        if not email:
            messages.error(request, 'Email is required.')
            return render(request, 'forgot_password.html')

        try:
            employer = Employer.objects.get(email=email)

            # --- START of ADDED CODE ---
            now = timezone.now()
            # Check if the account is currently blocked before proceeding
            if employer.account_blocked_until and now < employer.account_blocked_until:
                messages.error(request, 'This account is temporarily blocked. Please try again later.')
                return redirect('login') # Redirect to prevent further action
            # --- END of ADDED CODE ---

            # Check if OTP generation is blocked for this user before generating/sending OTP
            if employer.otp_blocked_until and now < employer.otp_blocked_until:
                messages.error(request, 'You cannot request a password reset OTP while your account is temporarily blocked.')
                employer.save() # Ensure any updates before this point are saved
                return render(request, 'forgot_password.html') # Stay on forgot password page

            employer.failed_otp_attempts = 0 # Reset OTP attempts for password reset flow
            employer.forgot_password_timestamp = timezone.now()
            employer.save() # Save before generating OTP to ensure timestamp is recorded

            employer.generate_reset_otp() # This should also save the OTP and expiry
            subject = 'Your Password Reset Code'
            message_body = f"Hi {employer.first_name},\n\nYour password reset code is: {employer.reset_otp}"
            try:
                send_mail(subject, message_body, settings.DEFAULT_FROM_EMAIL, [email])
                request.session['reset_email'] = email
                messages.info(request, 'Please check your registered mail for the password reset OTP.')
                return redirect('verify_reset_otp')
            except (BadHeaderError, SMTPException) as e:
                print(f"Forgot password email sending failed for {email}: {e}")
                messages.warning(request, "Failed to send password reset OTP. Please try again.")
                return render(request, 'forgot_password.html')
            employer.save() # Save after OTP generation/sending attempt

        except Employer.DoesNotExist:
            # This part remains unchanged
            messages.error(request, 'Email not registered.')
            return render(request, 'forgot_password.html')
        except Exception as e:
            # This part remains unchanged
            print(f"Forgot password general error: {e}")
            messages.error(request, 'An unexpected error occurred.')
            return render(request, 'forgot_password.html')

    response = render(request, 'forgot_password.html')
    # Add cache prevention headers
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

@never_cache
def verify_reset_otp(request):
    # Check if user is already authenticated
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            # User is already logged in, redirect to home
            return redirect('home')
        except Employer.DoesNotExist:
            # Session exists but user doesn't exist, clear session
            request.session.flush()
    
    email = request.session.get('reset_email')
    if not email: return redirect('forgot_password')

    try:
        employer = Employer.objects.get(email=email)
    except Employer.DoesNotExist:
        messages.error(request, 'User not found.')
        return redirect('forgot_password')

    if request.method == 'POST':
        otp = request.POST.get('otp', '').strip()
        now = timezone.now()

        if employer.otp_blocked_until and now < employer.otp_blocked_until:
            messages.error(request, 'Account is blocked for 24 hours due to multiple failed password reset attempts.')
            return render(request, 'verify.html', {'employer': employer})

        if str(employer.reset_otp) == otp and employer.reset_otp_expiry_timestamp and employer.reset_otp_expiry_timestamp > now:
            employer.failed_otp_attempts = 0
            employer.save() # Save the reset attempts
            request.session['reset_verified'] = True
            messages.success(request, 'OTP verified. You can now reset your password.')
            return redirect('reset_password')
        else:
            employer.failed_otp_attempts += 1
            if employer.failed_otp_attempts >= 3:
                employer.otp_blocked_until = now + timedelta(hours=24)
                # ... (rest of the block logic)
                messages.error(request, 'Account blocked for 24 hours.')
            else:
                remaining_attempts = 3 - employer.failed_otp_attempts

def verify_reset_otp(request):
    email = request.session.get('reset_email')
    if not email:
        return redirect('forgot_password')

    try:
        employer = Employer.objects.get(email=email)
    except Employer.DoesNotExist:
        messages.error(request, 'User not found.')
        return redirect('forgot_password')

    # ## FIX: Define the full context early
    context = {
        'employer': employer,
        'otp_expiry_timestamp': employer.reset_otp_expiry_timestamp.isoformat() if employer.reset_otp_expiry_timestamp else None
    }

    if request.method == 'POST':
        otp = request.POST.get('otp', '').strip()
        now = timezone.now()

        if employer.otp_blocked_until and now < employer.otp_blocked_until:
            messages.error(request, 'Account is blocked for 24 hours due to multiple failed password reset attempts.')
            return render(request, 'verify.html', context) # Use the full context

        # Check if OTP is valid and not expired
        if str(employer.reset_otp) == otp and employer.reset_otp_expiry_timestamp and employer.reset_otp_expiry_timestamp > now:
            # ## FIX: Invalidate the OTP immediately after use
            employer.reset_otp = None
            employer.reset_otp_expiry_timestamp = None
            employer.failed_otp_attempts = 0
            employer.save() # Save all changes

            request.session['reset_verified'] = True
            messages.success(request, 'OTP verified. You can now reset your password.')
            return redirect('reset_password')
        else:
            # Handle invalid or expired OTP
            employer.failed_otp_attempts += 1
            if employer.failed_otp_attempts >= 3:
                employer.otp_blocked_until = now + timedelta(hours=24)
                messages.error(request, 'Too many failed attempts. Your account is now blocked for 24 hours.')
            else:
                remaining_attempts = 3 - employer.failed_otp_attempts
                messages.error(request, f'Invalid or expired OTP. You have {remaining_attempts} attempts remaining.')

            employer.save()
            # Fall through to render the page again with error messages
        messages.error(request, f'Invalid or expired OTP. You have {remaining_attempts} attempts remaining.')

    return render(request, 'verify.html', context)

@never_cache
def resend_reset_otp(request):
    # Check if user is already authenticated
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            # User is already logged in, redirect to home
            return redirect('home')
        except Employer.DoesNotExist:
            # Session exists but user doesn't exist, clear session
            request.session.flush()
    
    email = request.session.get('reset_email')
    if not email: return redirect('forgot_password')
    try:
        employer = Employer.objects.get(email=email)
    except Employer.DoesNotExist:
        messages.error(request, 'User not found.')
        return redirect('forgot_password')

    now = timezone.now()
    if employer.otp_blocked_until and now < employer.otp_blocked_until:
        messages.error(request, 'You cannot resend OTP while your account is temporarily blocked.')
        return redirect('verify_reset_otp')

    employer.generate_reset_otp() # Generate OTP only if not blocked
    subject = 'Your New Password Reset Code' # Adjust subject for clarity if needed
    message_body = f"Your new password reset code is: {employer.reset_otp}"
    try:
        send_mail(subject, message_body, settings.DEFAULT_FROM_EMAIL, [email])
        messages.success(request, 'A new OTP has been sent to your email.')
    except (BadHeaderError, SMTPException) as e:
        print(f"Resend OTP email failed for {email}: {e}")
        messages.warning(request, "Failed to send new OTP. Please try again.")
    employer.save() # Save after OTP generation/sending attempt
    return redirect('verify_reset_otp')

@never_cache
def reset_password(request):
    # Check if user is already authenticated
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            # User is already logged in, redirect to home
            return redirect('home')
        except Employer.DoesNotExist:
            # Session exists but user doesn't exist, clear session
            request.session.flush()
    
    # Security check: Ensure user has verified their OTP first
    if not request.session.get('reset_verified'):
        messages.warning(request, 'Please verify your OTP before resetting the password.')
        return redirect('forgot_password')

    email = request.session.get('reset_email')
    if not email:
        messages.error(request, 'Your session has expired. Please start the process again.')
        return redirect('forgot_password')

    if request.method == 'POST':
        new_password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        errors = []

        # --- Password Validation Logic ---
        if not new_password or not confirm_password:
            errors.append('Both password fields are required.')

        if new_password != confirm_password:
            errors.append('Passwords do not match.')

        # Password Complexity/Strength Validation
        if len(new_password) < 8:
            errors.append('Password must be at least 8 characters long.')
        if not re.search(r'[A-Z]', new_password):
            errors.append('Password must contain at least one uppercase letter.')
        if not re.search(r'[a-z]', new_password):
            errors.append('Password must contain at least one lowercase letter.')
        if not re.search(r'[0-9]', new_password):
            errors.append('Password must contain at least one number.')
        if not re.search(r'[^A-Za-z0-9]', new_password): # Checks for at least one special character
            errors.append('Password must contain at least one special character.')

        # If there are any errors, send them back to the user
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'reset_password.html')

        try:
            employer = Employer.objects.get(email=email)

            # Check if the new password is the same as the old one
            if new_password == employer.password:
                messages.error(request, 'Your new password cannot be the same as your old one.')
                return render(request, 'reset_password.html')

            # Update the user object with the new password
            employer.password = new_password

            # Clear all related session and database tokens
            employer.reset_otp = None
            employer.reset_otp_expiry_timestamp = None
            employer.save()

            # Clean up session keys used in the reset flow
            if 'reset_email' in request.session:
                del request.session['reset_email']
            if 'reset_verified' in request.session:
                del request.session['reset_verified']

            messages.success(request, 'Your password has been reset successfully. Please log in.')
            return redirect('login')

        except Employer.DoesNotExist:
            messages.error(request, 'User not found. Please start the process again.')
            return redirect('forgot_password')
        except Exception as e:
            print(f"Error during password reset: {e}")
            messages.error(request, 'An unexpected error occurred.')
            return render(request, 'reset_password.html')

    # This handles the GET request (initial page load)
    return render(request, 'reset_password.html')

# --- (Other views and code remain unchanged) ---

# --- Other Views ---
@never_cache
def home(request):
    # This view can also be updated similarly if it's your main page
    user_email = request.session.get('user_email')
    if not user_email:
        return redirect('login')
    try:
        employer = Employer.objects.get(email=user_email)
        context = {
            'employer': employer
        }
        response = render(request, 'home.html', context)
        # Add cache prevention headers
        response['Cache-Control'] = 'no-cache, no-store, must-revalidate, private'
        response['Pragma'] = 'no-cache'
        response['Expires'] = '0'
        response['X-Frame-Options'] = 'DENY'
        response['X-Content-Type-Options'] = 'nosniff'
        return response
    except Employer.DoesNotExist:
        return redirect('logout')

@never_cache
def logout(request):
    # Preserve support session data before clearing main session
    support_data = {}
    if request.session.get('is_support'):
        support_data = {
            'is_support': request.session.get('is_support'),
            'support_user': request.session.get('support_user'),
            'support_user_email': request.session.get('support_user_email')
        }
    
    # Clear all session data
    request.session.flush()
    
    # Restore support session data if it existed
    if support_data:
        for key, value in support_data.items():
            request.session[key] = value
    
    messages.success(request, "You have been logged out successfully.")
    # Go via a page that clears client storage/history then goes to login
    response = redirect('/post-logout/')
    # Add headers to clear browser cache and history
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate, private'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    response['Clear-Site-Data'] = '"cache", "storage"'
    return response

@never_cache
def main_page(request):
    # Main page is accessible without authentication
    # If user is already authenticated, redirect to home
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            return redirect('home')  # Redirect authenticated users to home page
        except Employer.DoesNotExist:
            # Clear invalid session
            request.session.flush()
    
    # For non-authenticated users, show the main landing page
    return render(request, 'MainPage.html')

@never_cache
def post_logout_page(request):
    # Render a tiny page that clears storage and immediately sends user to login.
    response = render(request, 'post_logout.html')
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate, private'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

@never_cache
def company_profile(request):
    user_email = request.session.get('user_email')
    if not user_email:
        messages.info(request, "Please log in to access this page.")
        return redirect('login')
    try:
        employer = Employer.objects.get(email=user_email)
        return render(request, 'company_profile.html', {'employer': employer})
    except Employer.DoesNotExist:
        return redirect('logout')

def interviewer_page_view(request):
    # This view simply renders your interviewer interface HTML file.
    return render(request, 'interviewer_interface.html')


@never_cache
def team_members(request):
    if 'user_id' not in request.session:
        messages.info(request, "Please log in to access this page.")
        return redirect('login')
    return render(request, 'team_members.html')
@never_cache
def dashboard_page(request):
    # Get the email of the logged-in user from the session
    user_email = request.session.get('user_email')
    if not user_email:
        # If no user is logged in, redirect to the login page
        return redirect('login')

    try:
        # Fetch the full user object from the database using the email
        employer = Employer.objects.get(email=user_email)

        # Prepare the context dictionary to pass data to the template
        context = {
            'employer': employer,
        }
        # Render the dashboard template, passing the user's data to it
        return render(request, "dashboard.html", context)

    except Employer.DoesNotExist:
        # If the user in the session doesn't exist in the DB, log them out
        messages.error(request, "Could not find your user profile. Please log in again.")
        return redirect('logout')


@never_cache
def live_interview_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "liveinterview.html", {"employer": employer})

@never_cache
def manage_task(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "managetask.html", {"employer": employer})

@never_cache
def candidate_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "candidate.html", {"employer": employer})



@never_cache
def question_library_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "question_library.html", {"employer": employer})

@never_cache
def java_advanced_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "java_advanced_assessment.html", {"employer": employer})

@never_cache
def advanced_devops_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'advanced_devops_assessment.html', {"employer": employer})

@never_cache
def python_advanced_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'python_advanced_assessment.html', {"employer": employer})

@never_cache
def python_fundamentals_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'python_fundamentals_assessment.html', {"employer": employer})

@never_cache
def javascript_fundamentals_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'javascript_fundamentals.html', {"employer": employer})

@never_cache
def devops_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'devops_assessment.html', {"employer": employer})

@never_cache
def cybersecurity_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'cybersecurity_assessment.html', {"employer": employer})

@never_cache
def cybersecurity_advanced_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'cybersecurity_advanced_assessment.html', {"employer": employer})

#////////////////////////////////////////////////////////////////\


@never_cache
def aptitude_general_assessment(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'aptitude_assessment.html', {"employer": employer})


#/////////////////////////////////////////////////////////////////////////
@never_cache
def assessment_summary(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "assessment_summary.html", {"employer": employer})

@never_cache
def assessment_library_page(request):
    if not request.session.get('user_email'):
        return redirect('login')

    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    assessments = Assessment.objects.filter(is_deleted=False, employer=employer).prefetch_related('questions').order_by('-id')
    assessment_list = []
    for assessment in assessments:
        questions = assessment.questions.all()
        total_points = sum(q.points or 0 for q in questions)

        # Parse time (if stored as timedelta or mm:ss)
        total_time_seconds = sum(q.time_limit.total_seconds() if q.time_limit else 0 for q in questions)
        total_time_min = total_time_seconds // 60

        # Compute display name
        raw_name = (assessment.name or '').strip()
        display_name = raw_name
        try:
            parts = raw_name.rsplit(' - ', 1)
            if len(parts) == 2 and parts[1].strip().isdigit():
                display_name = parts[0]
        except Exception:
            display_name = raw_name

        assessment_list.append({
            'id': assessment.id,
            'name': assessment.name,
            'display_name': display_name,
            'created_at': assessment.created_at,
            'questions': questions,
            'total_points': total_points,
            'total_time_min': total_time_min,
            'total_questions': questions.count(),
        })

    return render(request, "assessment_library.html", {
        "assessments": assessment_list,
        "employer": employer   # 👈 now available in template
    })

@csrf_exempt
def get_deleted_assessments(request):
    """Return all assessments deleted within the last 30 days for the logged-in employer."""
    if request.method == "GET":
        # Check authentication
        user_email = request.session.get('user_email')
        if not user_email:
            return JsonResponse({"error": "Authentication required"}, status=401)
        
        try:
            employer = Employer.objects.get(email=user_email)
        except Employer.DoesNotExist:
            return JsonResponse({"error": "Employer not found"}, status=404)
        
        cutoff = timezone.now() - timedelta(days=30)
        assessments = Assessment.objects.filter(is_deleted=True, deleted_at__gte=cutoff, employer=employer)
        data = [
            {
                "id": a.id,
                "name": a.name,
                "deleted_at": a.deleted_at.strftime("%Y-%m-%d %H:%M"),
                "total_questions": a.questions.count(),
                "total_points": a.total_points,
                "total_time": a.total_time_display or int(a.total_time.total_seconds() // 60),
            }
            for a in assessments
        ]
        return JsonResponse({"assessments": data})
    return JsonResponse({"error": "Invalid method"}, status=405)
 


@never_cache
def assessments_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
 
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
        
    assessments = Assessment.objects.filter(is_deleted=False, employer=employer).prefetch_related('questions').order_by('-id')
    assessment_list = []
    for assessment in assessments:
        candidates = CandidateInvite.objects.filter(assessment=assessment)
        total_candidates = candidates.count()
        invited = total_candidates  # Or use another field if you have a real "invited" status
        submitted = CandidateInvite.objects.filter(assessment=assessment, submitted=True).count()
        evaluated = submitted
        shortlisted = 0
        questions = assessment.questions.all()
        total_points = sum(q.points or 0 for q in questions)
 
        # FIX: Use time_limit instead of time
        total_time_seconds = sum(
            q.time_limit.total_seconds() if q.time_limit else 0
            for q in questions
        )
        total_time_min = total_time_seconds // 60
 
        assessment_list.append({
            'id': assessment.id,
            'name': assessment.name,
            'created_at': assessment.created_at,
            'questions': questions,
            'total_points': total_points,
            'total_time_min': total_time_min,
            'total_questions': questions.count(),
            'total_candidates': total_candidates,
            'invited': invited,
            'submitted': submitted,
            'evaluated': evaluated,
            'shortlisted': shortlisted,
            'is_completed': assessment.is_completed,
            'completed_at': assessment.completed_at,
        })
 
    return render(request, "assessments.html", {
        "assessments": assessment_list,
        "employer": employer   # 👈 now you have logged-in employer details
    })

@csrf_exempt
def update_assessment_completion(request):
    """API endpoint to update assessment completion status"""
    if request.method != 'POST':
        return JsonResponse({"error": "Method not allowed"}, status=405)
    
    if not request.session.get('user_email'):
        return JsonResponse({"error": "Not authenticated"}, status=401)
    
    try:
        data = json.loads(request.body)
        assessment_ids = data.get('assessment_ids', [])
        is_completed = data.get('is_completed', False)
        
        if not assessment_ids:
            return JsonResponse({"error": "No assessment IDs provided"}, status=400)
        
        # Update assessments
        from django.utils import timezone
        updated_count = Assessment.objects.filter(
            id__in=assessment_ids,
            is_deleted=False
        ).update(
            is_completed=is_completed,
            completed_at=timezone.now() if is_completed else None
        )
        
        return JsonResponse({
            "success": True,
            "updated_count": updated_count,
            "message": f"Successfully updated {updated_count} assessment(s)"
        })
        
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@never_cache
def invite_options_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    return render(request, "invite_options.html", {"employer": employer})

# In employer_app/views.py


from django.views.decorators.csrf import csrf_exempt # <-- Make sure this line exists!
import json
# ... (other imports)



@never_cache
def manual_testing_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "manual_testing_assessment.html", {"employer": employer})

@never_cache
def advanced_manual_testing_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "advanced_manual_testing_assessment.html", {"employer": employer})

@never_cache
def coding_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "coding/Coding_Assessment.html", {"employer": employer})

###########################################################################
@never_cache
def coding_question_creation_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    import time
    timestamp = int(time.time())
    return render(request, "coding/Question_Coding.html", {"employer": employer, "timestamp": timestamp, "request": request})

@never_cache
def coding_test_case_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "coding/Test_case.html", {"employer": employer, "request": request})

@never_cache
def coding_allowed_languages_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "coding/Allowed_Languages.html", {"employer": employer, "request": request})
 
@never_cache
def coding_preview_question_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "coding/preview_question.html", {"employer": employer, "request": request})

@never_cache
def coding_review_page_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    import json
    context = {
        "employer": employer, 
        "request": request,
        "recent_question": None,
        "recent_question_json": "null"
    }
    
    # Check if there's a recently created question from manual creation (from session)
    recent_question_id = request.session.get('recent_question_id')
    if recent_question_id:
        try:
            from assessment.models import Question
            recent_question = Question.objects.get(id=recent_question_id)
            
            # Create a JSON-serializable version of the question
            recent_question_data = {
                'id': recent_question.id,
                'title': recent_question.title,
                'difficulty': recent_question.difficulty,
                'time_to_answer': recent_question.time_to_answer,
                'points': recent_question.points or 1,
                'description': recent_question.description,
                'allowed_languages': recent_question.allowed_languages or '',
                'code_stubs': recent_question.code_stubs or ''
            }
            
            context['recent_question_json'] = json.dumps(recent_question_data)
            context['recent_question'] = recent_question
            # Clear the session after retrieving the question
            del request.session['recent_question_id']
        except Exception as e:
            print(f"Error fetching recent question from session: {e}")
    
    return render(request, "coding/Review_Page.html", context)

###########################################################################


@never_cache
def coding_question_creation_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    import time
    timestamp = int(time.time())
    return render(request, "coding/Question_Coding.html", {"employer": employer, "timestamp": timestamp, "request": request})

@never_cache
def coding_difficulty_levels_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "coding/Difficulty_levels.html", {"employer": employer})

@never_cache
def coding_library_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "coding/Coding_Library.html", {"employer": employer})

@never_cache
def coding_get_questions_api(request):
    if not request.session.get('user_email'):
        return JsonResponse({'error': 'Unauthorized'}, status=401)
    
    try:
        from assessment.models import Question
        import json
        
        # Get difficulty level from query parameters
        level = request.GET.get('level', 'all')
        
        # Filter questions based on difficulty level
        questions_query = Question.objects.all()
        
        if level == 'beginner':
            questions_query = questions_query.filter(difficulty__in=['Basic', 'Novice'])
        elif level == 'intermediate':
            questions_query = questions_query.filter(difficulty='Intermediate')
        elif level == 'advanced':
            questions_query = questions_query.filter(difficulty__in=['Advanced', 'Expert'])
        
        # Convert to list format expected by frontend
        questions = []
        for question in questions_query:
            # Parse selected topics if available
            topics = []
            if question.selected_topics:
                try:
                    topics = json.loads(question.selected_topics)
                except:
                    topics = []
            
            # Determine domain based on allowed_languages
            domain = "Programming"  # Default
            allowed_languages = []
            if question.allowed_languages:
                try:
                    allowed_languages = json.loads(question.allowed_languages)
                    if 'sql' in allowed_languages:
                        domain = "SQL"
                except:
                    pass
            
            # Get test cases for this question
            test_cases = []
            for tc in question.test_cases.all():
                test_cases.append({
                    'description': tc.description or '',
                    'input_data': tc.input_data or '',
                    'output_data': tc.output_data or '',
                    'categories': tc.categories or '',
                    'weightage': tc.weightage or 0
                })
            
            questions.append({
                "id": question.id,
                "title": question.title,
                "difficulty": question.difficulty,
                "topic": topics[0] if topics else "General",
                "points": question.points,
                "description": question.description,
                "domain": domain,
                "time_to_answer": question.time_to_answer,
                "tags": question.tags or "",
                "hint": question.hint or "",
                "instructions": question.instructions or "",
                "allowed_languages": allowed_languages,
                "test_cases": test_cases
            })
        
        return JsonResponse({'questions': questions})
        
    except Exception as e:
        print(f"DEBUG: Error fetching questions: {str(e)}")  # Debug logging
        import traceback
        traceback.print_exc()  # Print full traceback
        return JsonResponse({'error': str(e)}, status=500)


@never_cache
def debug_questions_view(request):
    """Debug view to check if questions are being saved"""
    try:
        from assessment.models import Question
        from django.db import connection
        
        # Check if the table exists
        with connection.cursor() as cursor:
            cursor.execute("SELECT name FROM sys.tables WHERE name = 'assessment_question'")
            table_exists = cursor.fetchone()
        
        # Try to get questions
        questions = Question.objects.all()
        question_data = []
        for q in questions:
            question_data.append({
                'id': q.id,
                'title': q.title,
                'difficulty': q.difficulty,
                'created_at': q.created_at
            })
        
        return JsonResponse({
            'table_exists': table_exists is not None,
            'total_questions': questions.count(),
            'questions': question_data,
            'database_info': {
                'engine': connection.vendor,
                'database_name': connection.settings_dict['NAME']
            }
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({'error': str(e)}, status=500)

@never_cache
def test_create_question_view(request):
    """Test view to create a simple question"""
    try:
        from assessment.models import Question
        import json
        
        # Create a simple test question
        question = Question.objects.create(
            title="Test Question",
            description="This is a test question",
            difficulty="Basic",
            depth_of_knowledge="Recall & Reproduction",
            points=5,
            time_to_answer="00:05:00",
            domain="Tech",
            tags="test",
            selected_topics=json.dumps(["test"]),
            allowed_languages=json.dumps(["python"]),
            code_stubs=json.dumps({"python": "def solution():\n    pass"})
        )
        
        return JsonResponse({
            'status': 'success',
            'message': f'Test question created with ID: {question.id}',
            'question_id': question.id
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@never_cache
def create_assessment_api(request):
    """API to create an assessment from selected questions"""
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    if not request.session.get('user_email'):
        return JsonResponse({'error': 'Unauthorized'}, status=401)
    
    try:
        import json
        from assessment.models import Assessment, Question  # Use assessment app models
        
        data = json.loads(request.body)
        question_ids = data.get('question_ids', [])
        timer = data.get('timer', 3600)
        
        if not question_ids:
            return JsonResponse({'error': 'No questions selected'}, status=400)
        
        # Get the questions from assessment app
        questions = Question.objects.filter(id__in=question_ids)
        if not questions.exists():
            return JsonResponse({'error': 'Questions not found'}, status=404)
        
        # Create the assessment using assessment app model
        assessment = Assessment.objects.create(
            timer=timer,
            type='automatic'  # Set type to automatic for API-created assessments
        )
        assessment.questions.set(questions)
        
        print(f"DEBUG: Created assessment with ID: {assessment.id}, Questions: {question_ids}")
        
        return JsonResponse({
            'status': 'success',
            'assessment_id': assessment.id,
            'message': 'Assessment created successfully'
        })
        
    except Exception as e:
        print(f"DEBUG: Error creating assessment: {str(e)}")
        import traceback
        traceback.print_exc()
        return JsonResponse({'error': str(e)}, status=500)

@never_cache
def assessment_start_view(request, assessment_id):
    """View to start an assessment and show the compiler page"""
    if not request.session.get('user_email'):
        return redirect('login')
    
    try:
        from assessment.models import Assessment
        import json
        
        # Get the assessment
        assessment = Assessment.objects.get(id=assessment_id)
        questions = assessment.questions.all()
        
        # Prepare questions data for the template
        questions_data = []
        for question in questions:
            # Parse JSON fields
            selected_topics = []
            allowed_languages = []
            code_stubs = {}
            
            if question.selected_topics:
                try:
                    selected_topics = json.loads(question.selected_topics)
                except:
                    selected_topics = []
            
            if question.allowed_languages:
                try:
                    allowed_languages = json.loads(question.allowed_languages)
                except:
                    allowed_languages = []
            
            if question.code_stubs:
                try:
                    code_stubs = json.loads(question.code_stubs)
                except:
                    code_stubs = {}
            
            # Get test cases for this question
            test_cases = []
            try:
                from assessment.models import TestCase
                test_case_objects = TestCase.objects.filter(question=question)
                print(f"DEBUG: Found {test_case_objects.count()} test cases for question {question.id}")
                for tc in test_case_objects:
                    test_cases.append({
                        'input': tc.input_data or '',
                        'expected_output': tc.output_data or '',
                        'description': tc.description or '',
                        'weightage': tc.weightage or 0
                    })
                print(f"DEBUG: Test cases for question {question.id}: {test_cases}")
            except Exception as e:
                print(f"DEBUG: Error loading test cases for question {question.id}: {e}")
                test_cases = []
            
            questions_data.append({
                'id': question.id,
                'title': question.title,
                'description': question.description,
                'difficulty': question.difficulty,
                'points': question.points,
                'time_to_answer': question.time_to_answer,
                'selected_topics': selected_topics,
                'allowed_languages': allowed_languages,
                'code_stubs': code_stubs,
                'hint': question.hint or '',
                'instructions': question.instructions or '',
                'test_cases': test_cases
            })
        
        # Convert questions data to JSON for JavaScript
        import json
        questions_json = json.dumps(questions_data)
        
        context = {
            'assessment': assessment,
            'questions': questions_data,
            'questions_json': questions_json,  # JSON string for JavaScript
            'timer': assessment.timer,
            'total_questions': len(questions_data),
            'compiler_backend_url': ''  # Django handles compilation directly with Docker
        }
        
        return render(request, "coding/compiler.html", context)
        
    except Assessment.DoesNotExist:
        return JsonResponse({'error': 'Assessment not found'}, status=404)
    except Exception as e:
        print(f"DEBUG: Error starting assessment: {str(e)}")
        import traceback
        traceback.print_exc()
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@never_cache
def assessment_manual_api(request):
    if request.method != 'POST':
        return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)
    
    if not request.session.get('user_email'):
        return JsonResponse({'status': 'error', 'message': 'Unauthorized'}, status=401)
    
    try:
        import json
        from assessment.models import Question, TestCase
        
        data = json.loads(request.body)
        print(f"DEBUG: Received question data: {data}")  # Debug logging
        
        # Test database connection
        try:
            question_count = Question.objects.count()
            print(f"DEBUG: Current question count in database: {question_count}")
        except Exception as db_error:
            print(f"DEBUG: Database error: {db_error}")
            return JsonResponse({'status': 'error', 'message': f'Database error: {str(db_error)}'}, status=500)
        
        # Extract question data
        title = data.get('title', '')
        description = data.get('description', '')
        difficulty = data.get('difficulty', '')
        depth_of_knowledge = data.get('depth_of_knowledge', '')
        points = data.get('points', 1)
        time_to_answer = data.get('time_to_answer', '00:05:00')
        domain = data.get('domain', 'Tech')  # Use 'Tech' to match migration
        tags = data.get('tags', '')
        hint = data.get('hint', '')
        instructions = data.get('instructions', '')
        available_in_interview = data.get('available_in_interview', False)
        enable_watermark = data.get('enable_watermark', True)
        deliver_fullscreen = data.get('deliver_fullscreen', False)
        selected_topics = data.get('selected_topics', [])
        allowed_languages = data.get('selected_languages', [])
        code_stubs = data.get('code_stubs', {})
        test_cases = data.get('test_cases', [])
        
        # Get the employer
        user_email = request.session.get('user_email')
        employer = None
        try:
            from employer_app.models import Employer
            employer = Employer.objects.get(email=user_email)
        except Employer.DoesNotExist:
            print(f"DEBUG: Employer not found for email: {user_email}")
        
        # Create the question using the correct Question model
        question = Question.objects.create(
            title=title,
            description=description,
            difficulty=difficulty,
            depth_of_knowledge=depth_of_knowledge,
            points=int(points) if points else 1,
            time_to_answer=time_to_answer,
            domain=domain,
            tags=tags,
            hint=hint,
            instructions=instructions,
            available_in_interview=available_in_interview,
            enable_watermark=enable_watermark,
            deliver_fullscreen=deliver_fullscreen,
            selected_topics=json.dumps(selected_topics),
            allowed_languages=json.dumps(allowed_languages),
            code_stubs=json.dumps(code_stubs),
            employer=employer
        )
        print(f"DEBUG: Created question with ID: {question.id}")  # Debug logging
        
        # Create test cases using TestCase model
        for test_case_data in test_cases:
            TestCase.objects.create(
                question=question,
                description=test_case_data.get('description', ''),
                input_data=test_case_data.get('input_data', ''),
                output_data=test_case_data.get('output_data', ''),
                categories=test_case_data.get('categories', ''),
                weightage=float(test_case_data.get('weightage', 1.0)) if test_case_data.get('weightage') else 1.0
            )
        
        # Set session data for review page
        request.session['recent_question_id'] = question.id
        
        return JsonResponse({
            'status': 'success', 
            'message': 'Question saved successfully!',
            'question_id': question.id,
            'redirect_url': '/coding/review-page/'
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'Invalid JSON data'}, status=400)
    except Exception as e:
        print(f"DEBUG: Error saving question: {str(e)}")  # Debug logging
        import traceback
        traceback.print_exc()  # Print full traceback
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)

@never_cache
def team_members_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "team_members.html", {"employer": employer})

@never_cache
def company_profile_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "company_profile.html", {"employer": employer})

@never_cache
def setting_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, "setting.html", {"employer": employer})


    # Example logic: if invite_code is valid, redirect to home
    if invite_code == "valid-invite-code":  # Replace with actual validation logic
        return redirect('home')

    messages.error(request, "Invalid invite code.")
    return redirect('login')

@never_cache
def automatic_assessment_view(request):
    """
    Handles the "Automatic Assessment" creation form.
    Saves the assessment with its name, language, and level to the database.
    """
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == "POST":
        language = request.POST.get("language")
        level = request.POST.get("level")
        assignment_name = request.POST.get("assignmentName")
        start_time_str = request.POST.get("start_time")
        end_time_str = request.POST.get("end_time")
        time_limit_str = request.POST.get("time_limit")

        if not all([language, level, assignment_name]):
            return render(request, "Automatic.html", {
                "error": "Please fill all required fields.",
                "employer": employer
            })

        mapped_level = LEVEL_MAP.get(level)
        model = MODEL_MAP.get(language.lower()) if language else None
        removed_questions = request.session.get('removed_questions', [])

        questions = []
        if model and mapped_level:
            questions = model.objects.filter(
                difficulty__iexact=mapped_level
            ).exclude(question_id__in=removed_questions)

        start_time_dt = parse_datetime(start_time_str) if start_time_str else None
        end_time_dt = parse_datetime(end_time_str) if end_time_str else None
        time_limit_int = int(time_limit_str) if time_limit_str and time_limit_str.isdigit() else None

        # First try to get existing assessment
        try:
            assessment = Assessment.objects.get(name=assignment_name)
            # If assessment exists, update it to automatic type
            assessment.type = 'automatic'
            assessment.employer = employer
            assessment.start_time = start_time_dt
            assessment.end_time = end_time_dt
            assessment.time_limit = time_limit_int
            assessment.language = language
            assessment.level = level
            assessment.save()
            created = False
        except Assessment.DoesNotExist:
            # If assessment doesn't exist, create new one
            assessment = Assessment.objects.create(
                name=assignment_name,
                type='automatic',  # Set type to automatic for automatic assessments
                employer=employer,  # Associate with the employer
                start_time=start_time_dt,
                end_time=end_time_dt,
                time_limit=time_limit_int,
                language=language,
                level=level,
            )
            created = True

        # Save selected questions to the database
        if created or assessment.questions.count() == 0:
            # Clear existing questions if updating
            assessment.questions.all().delete()
            
            # Create Question objects from the selected questions
            for q in questions:
                # Parse time from the question
                try:
                    time_parts = q.time.split('-') if q.time else ['5', '0']
                    minutes = int(time_parts[0]) if len(time_parts) > 0 else 5
                    seconds = int(time_parts[1]) if len(time_parts) > 1 else 0
                    time_limit = timedelta(minutes=minutes, seconds=seconds)
                except (ValueError, AttributeError):
                    time_limit = timedelta(minutes=5)
                
                # Map question_type to fit the Question model's constraints
                question_type_mapping = {
                    'Multiple Choice': 'MCQ',
                    'Multiple Selection': 'MSQ',
                    'Text Entry': 'Text',
                    'Coding': 'Code',
                    'File Upload': 'Upload',
                }
                mapped_question_type = question_type_mapping.get(q.question_type, 'MCQ')
                
                # Map domain to fit the Question model's constraints
                domain_mapping = {
                    'JavaScript': 'TECH',
                    'Python': 'TECH',
                    'SQL': 'TECH',
                    'SAP SD': 'TECH',
                    'Test Design Strategy': 'TECH',
                    'Quality Terminology': 'TECH',
                    'Test Design Techniques': 'TECH',
                    'Agile Testing': 'TECH',
                    'Risk Management': 'TECH',
                    'Test Management': 'TECH',
                    'Usability Testing': 'TECH',
                    'Test Estimation': 'TECH',
                    'Defect Management': 'TECH',
                    'Test Levels': 'TECH',
                    'Cross-Browser Testing': 'TECH',
                    'Localization Testing': 'TECH',
                    'Test Metrics': 'TECH',
                    'Test Types': 'TECH',
                    'Risk-Based Testing': 'TECH',
                    'Testing Principles': 'TECH',
                }
                mapped_domain = domain_mapping.get(q.domain, 'TECH')
                
                # Map depth_of_knowledge to fit the Question model's constraints
                depth_mapping = {
                    'Recall & Reproduction': 'Recall',
                    'Conceptual Understanding': 'Skill',
                    'Skill/Concept': 'Skill',
                    'Application': 'Skill',
                    'Analysis': 'Strategic',
                    'Strategic Thinking': 'Strategic',
                    'Extended Thinking': 'Extended',
                }
                mapped_depth = depth_mapping.get(q.depth_of_knowledge, 'Skill')
                
                # Get question text with fallback
                question_text = q.question_text_full
                if not question_text:
                    question_text = getattr(q, 'question_text', '')
                if not question_text:
                    question_text = getattr(q, 'text', '')
                if not question_text:
                    question_text = f"Question {len(assessment.questions.all()) + 1} - Please provide question text"

                # Map question_type to fit the Question model's constraints
                question_type_mapping = {
                    'Multiple Choice': 'MCQ',
                    'Multiple Selection': 'MSQ',
                    'Text Entry': 'Text',
                    'Coding': 'Code',
                    'File Upload': 'Upload',
                    'True or False': 'MCQ',
                }
                mapped_question_type = question_type_mapping.get(getattr(q, 'question_type', ''), 'MCQ')

                # Map domain to fit the Question model's constraints
                domain_mapping = {
                    'JavaScript': 'TECH',
                    'Python': 'TECH',
                    'SQL': 'TECH',
                    'SAP SD': 'TECH',
                    'Test Design Strategy': 'TECH',
                    'Quality Terminology': 'TECH',
                    'Test Design Techniques': 'TECH',
                    'Agile Testing': 'TECH',
                    'Risk Management': 'TECH',
                    'Test Management': 'TECH',
                    'Usability Testing': 'TECH',
                    'Test Estimation': 'TECH',
                    'Defect Management': 'TECH',
                    'Test Levels': 'TECH',
                    'Cross-Browser Testing': 'TECH',
                    'Localization Testing': 'TECH',
                    'Test Metrics': 'TECH',
                    'Test Types': 'TECH',
                    'Risk-Based Testing': 'TECH',
                    'Testing Principles': 'TECH',
                }
                mapped_domain = domain_mapping.get(getattr(q, 'domain', ''), 'TECH')

                # Map depth_of_knowledge to fit the Question model's constraints
                depth_mapping = {
                    'Recall & Reproduction': 'Recall',
                    'Conceptual Understanding': 'Skill',
                    'Skill/Concept': 'Skill',
                    'Application': 'Skill',
                    'Analysis': 'Strategic',
                    'Strategic Thinking': 'Strategic',
                    'Extended Thinking': 'Extended',
                }
                mapped_depth = depth_mapping.get(getattr(q, 'depth_of_knowledge', ''), 'Skill')

                # Parse time from the question to a timedelta
                try:
                    time_parts = getattr(q, 'time', None)
                    if isinstance(time_parts, str):
                        parts = time_parts.split('-') if time_parts else ['5', '0']
                        minutes = int(parts[0]) if len(parts) > 0 else 5
                        seconds = int(parts[1]) if len(parts) > 1 else 0
                    else:
                        minutes = int(float(time_parts)) if time_parts is not None else 5
                        seconds = 0
                    time_limit = timedelta(minutes=minutes, seconds=seconds)
                except Exception:
                    time_limit = timedelta(minutes=5)

                # Map values for Question model fields and compute time_limit
                question_type_mapping = {
                    'Multiple Choice': 'MCQ',
                    'Multiple Selection': 'MSQ',
                    'Text Entry': 'Text',
                    'Coding': 'Code',
                    'File Upload': 'Upload',
                    'True or False': 'MCQ',
                }
                mapped_question_type = question_type_mapping.get(getattr(q, 'question_type', ''), 'MCQ')

                domain_mapping = {
                    'JavaScript': 'TECH',
                    'Python': 'TECH',
                    'SQL': 'TECH',
                    'SAP SD': 'TECH',
                    'Test Design Strategy': 'TECH',
                    'Quality Terminology': 'TECH',
                    'Test Design Techniques': 'TECH',
                    'Agile Testing': 'TECH',
                    'Risk Management': 'TECH',
                    'Test Management': 'TECH',
                    'Usability Testing': 'TECH',
                    'Test Estimation': 'TECH',
                    'Defect Management': 'TECH',
                    'Test Levels': 'TECH',
                    'Cross-Browser Testing': 'TECH',
                    'Localization Testing': 'TECH',
                    'Test Metrics': 'TECH',
                    'Test Types': 'TECH',
                    'Risk-Based Testing': 'TECH',
                    'Testing Principles': 'TECH',
                }
                mapped_domain = domain_mapping.get(getattr(q, 'domain', ''), 'TECH')

                depth_mapping = {
                    'Recall & Reproduction': 'Recall',
                    'Conceptual Understanding': 'Skill',
                    'Skill/Concept': 'Skill',
                    'Application': 'Skill',
                    'Analysis': 'Strategic',
                    'Strategic Thinking': 'Strategic',
                    'Extended Thinking': 'Extended',
                }
                mapped_depth = depth_mapping.get(getattr(q, 'depth_of_knowledge', ''), 'Skill')

                try:
                    t = getattr(q, 'time', None)
                    if isinstance(t, str):
                        parts = t.split('-') if t else ['5', '0']
                        minutes = int(parts[0]) if len(parts) > 0 else 5
                        seconds = int(parts[1]) if len(parts) > 1 else 0
                    else:
                        minutes = int(float(t)) if t is not None else 5
                        seconds = 0
                    time_limit = timedelta(minutes=minutes, seconds=seconds)
                except Exception:
                    time_limit = timedelta(minutes=5)

                # Map fields and compute time for Question creation (preview auto branch)
                question_type_mapping = {
                    'Multiple Choice': 'MCQ',
                    'Multiple Selection': 'MSQ',
                    'Text Entry': 'Text',
                    'Coding': 'Code',
                    'File Upload': 'Upload',
                    'True or False': 'MCQ',
                }
                mapped_question_type = question_type_mapping.get(getattr(q, 'question_type', ''), 'MCQ')

                domain_mapping = {
                    'JavaScript': 'TECH',
                    'Python': 'TECH',
                    'SQL': 'TECH',
                    'SAP SD': 'TECH',
                    'Test Design Strategy': 'TECH',
                    'Quality Terminology': 'TECH',
                    'Test Design Techniques': 'TECH',
                    'Agile Testing': 'TECH',
                    'Risk Management': 'TECH',
                    'Test Management': 'TECH',
                    'Usability Testing': 'TECH',
                    'Test Estimation': 'TECH',
                    'Defect Management': 'TECH',
                    'Test Levels': 'TECH',
                    'Cross-Browser Testing': 'TECH',
                    'Localization Testing': 'TECH',
                    'Test Metrics': 'TECH',
                    'Test Types': 'TECH',
                    'Risk-Based Testing': 'TECH',
                    'Testing Principles': 'TECH',
                }
                mapped_domain = domain_mapping.get(getattr(q, 'domain', ''), 'TECH')

                depth_mapping = {
                    'Recall & Reproduction': 'Recall',
                    'Conceptual Understanding': 'Skill',
                    'Skill/Concept': 'Skill',
                    'Application': 'Skill',
                    'Analysis': 'Strategic',
                    'Strategic Thinking': 'Strategic',
                    'Extended Thinking': 'Extended',
                }
                mapped_depth = depth_mapping.get(getattr(q, 'depth_of_knowledge', ''), 'Skill')

                try:
                    t = getattr(q, 'time', None)
                    if isinstance(t, str):
                        parts = t.split('-') if t else ['5', '0']
                        minutes = int(parts[0]) if len(parts) > 0 else 5
                        seconds = int(parts[1]) if len(parts) > 1 else 0
                    else:
                        minutes = int(float(t)) if t is not None else 5
                        seconds = 0
                    time_limit = timedelta(minutes=minutes, seconds=seconds)
                except Exception:
                    time_limit = timedelta(minutes=5)

                # Map question_type, domain, depth and compute a time_limit for this auto question
                question_type_mapping = {
                    'Multiple Choice': 'MCQ',
                    'Multiple Selection': 'MSQ',
                    'Text Entry': 'Text',
                    'Coding': 'Code',
                    'File Upload': 'Upload',
                    'True or False': 'MCQ',
                }
                mapped_question_type = question_type_mapping.get(getattr(q, 'question_type', ''), 'MCQ')

                domain_mapping = {
                    'JavaScript': 'TECH',
                    'Python': 'TECH',
                    'SQL': 'TECH',
                    'SAP SD': 'TECH',
                    'Test Design Strategy': 'TECH',
                    'Quality Terminology': 'TECH',
                    'Test Design Techniques': 'TECH',
                    'Agile Testing': 'TECH',
                    'Risk Management': 'TECH',
                    'Test Management': 'TECH',
                    'Usability Testing': 'TECH',
                    'Test Estimation': 'TECH',
                    'Defect Management': 'TECH',
                    'Test Levels': 'TECH',
                    'Cross-Browser Testing': 'TECH',
                    'Localization Testing': 'TECH',
                    'Test Metrics': 'TECH',
                    'Test Types': 'TECH',
                    'Risk-Based Testing': 'TECH',
                    'Testing Principles': 'TECH',
                }
                mapped_domain = domain_mapping.get(getattr(q, 'domain', ''), 'TECH')

                depth_mapping = {
                    'Recall & Reproduction': 'Recall',
                    'Conceptual Understanding': 'Skill',
                    'Skill/Concept': 'Skill',
                    'Application': 'Skill',
                    'Analysis': 'Strategic',
                    'Strategic Thinking': 'Strategic',
                    'Extended Thinking': 'Extended',
                }
                mapped_depth = depth_mapping.get(getattr(q, 'depth_of_knowledge', ''), 'Skill')

                try:
                    t = getattr(q, 'time', None)
                    if isinstance(t, str):
                        parts = t.split('-') if t else ['5', '0']
                        minutes = int(parts[0]) if len(parts) > 0 else 5
                        seconds = int(parts[1]) if len(parts) > 1 else 0
                    else:
                        minutes = int(float(t)) if t is not None else 5
                        seconds = 0
                    time_limit = timedelta(minutes=minutes, seconds=seconds)
                except Exception:
                    time_limit = timedelta(minutes=5)

                # Map fields and compute time_limit for auto questions in preview
                question_type_mapping = {
                    'Multiple Choice': 'MCQ',
                    'Multiple Selection': 'MSQ',
                    'Text Entry': 'Text',
                    'Coding': 'Code',
                    'File Upload': 'Upload',
                    'True or False': 'MCQ',
                }
                mapped_question_type = question_type_mapping.get(getattr(q, 'question_type', ''), 'MCQ')

                domain_mapping = {
                    'JavaScript': 'TECH',
                    'Python': 'TECH',
                    'SQL': 'TECH',
                    'SAP SD': 'TECH',
                    'Test Design Strategy': 'TECH',
                    'Quality Terminology': 'TECH',
                    'Test Design Techniques': 'TECH',
                    'Agile Testing': 'TECH',
                    'Risk Management': 'TECH',
                    'Test Management': 'TECH',
                    'Usability Testing': 'TECH',
                    'Test Estimation': 'TECH',
                    'Defect Management': 'TECH',
                    'Test Levels': 'TECH',
                    'Cross-Browser Testing': 'TECH',
                    'Localization Testing': 'TECH',
                    'Test Metrics': 'TECH',
                    'Test Types': 'TECH',
                    'Risk-Based Testing': 'TECH',
                    'Testing Principles': 'TECH',
                }
                mapped_domain = domain_mapping.get(getattr(q, 'domain', ''), 'TECH')

                depth_mapping = {
                    'Recall & Reproduction': 'Recall',
                    'Conceptual Understanding': 'Skill',
                    'Skill/Concept': 'Skill',
                    'Application': 'Skill',
                    'Analysis': 'Strategic',
                    'Strategic Thinking': 'Strategic',
                    'Extended Thinking': 'Extended',
                }
                mapped_depth = depth_mapping.get(getattr(q, 'depth_of_knowledge', ''), 'Skill')

                try:
                    t = getattr(q, 'time', None)
                    if isinstance(t, str):
                        parts = t.split('-') if t else ['5', '0']
                        minutes = int(parts[0]) if len(parts) > 0 else 5
                        seconds = int(parts[1]) if len(parts) > 1 else 0
                    else:
                        minutes = int(float(t)) if t is not None else 5
                        seconds = 0
                    time_limit = timedelta(minutes=minutes, seconds=seconds)
                except Exception:
                    time_limit = timedelta(minutes=5)

                # Create the question
                question = Question.objects.create(
                    assessment=assessment,
                    question_text=question_text,
                    topic=q.topic,
                    question_type=mapped_question_type,
                    difficulty=q.difficulty,
                    depth_of_knowledge=mapped_depth,
                    domain=mapped_domain,
                    time_limit=time_limit,
                    points=int(q.points) if q.points.isdigit() else 2,
                )
                
                # Create options for the question
                if q.options:
                    for idx, option_text in enumerate(q.options):
                        is_correct = idx in q.correct_answers if q.correct_answers else False
                        Option.objects.create(
                            question=question,
                            text=option_text,
                            is_correct=is_correct
                        )

        request.session['assessment_language'] = language
        request.session['assessment_level'] = level
        request.session['assessment_name'] = assignment_name

        # Ensure DB total_time matches UI (sum of question time_limits)
        _recompute_and_save_total_time(assessment)

        return render(request, "assessment_questions.html", {
            "questions": questions,
            "language": language,
            "level": level,
            "employer": employer
        })

    # GET request
    request.session['removed_questions'] = []
    return render(request, "Automatic.html", {
        "employer": employer
    })


@never_cache
def candidate_preview_view(request):
    """
    UPDATED: Shows the final list of questions for preview purposes ONLY.
    This view no longer creates a token or a database entry.
    """
    assessment_name = request.session.get('assessment_name')
    if not assessment_name:
        return HttpResponse("Assessment context is missing. Please create an assessment first.", status=400)

    # Check authentication and get employer
    user_email = request.session.get('user_email')
    if not user_email:
        return HttpResponse("Authentication required.", status=401)
    
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return HttpResponse("Employer not found.", status=404)

    # Handle multiple assessments with the same name by getting the most recent one for this employer
    try:
        assessment = Assessment.objects.filter(name=assessment_name, employer=employer).order_by('-id').first()
        if not assessment:
            return HttpResponse(f"Assessment '{assessment_name}' not found.", status=404)
    except Exception as e:
        return HttpResponse(f"Error finding assessment: {str(e)}", status=500)
    language = request.session.get('assessment_language')
    level = request.session.get('assessment_level')
    removed_questions = request.session.get('removed_questions', [])

    mapped_level = LEVEL_MAP.get(level, "")
    model = MODEL_MAP.get(language.lower()) if language else None

    questions = []
    total_seconds = 0
    if model and mapped_level:
        # Get the final set of questions after removals
        questions = list(model.objects.filter(
            difficulty__iexact=mapped_level
        ).exclude(
            question_id__in=removed_questions
        ))

        # Calculate total time based on the final question list
        for q in questions:
            try:
                total_seconds += int(float(q.time)) * 60
            except (ValueError, TypeError):
                total_seconds += 60 # Default time if not specified

    # Render the preview page without creating any tokens or invites.
    return render(request, 'candidate_preview.html', {
        'questions': questions,
        'total_seconds': total_seconds,
    })

@never_cache
def assessment_questions_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    language = request.GET.get("language", "").lower()
    level = request.GET.get("level", "")
    level_map = {
        "fresher": "Beginner",
        "intermediate": "Intermediate",
        "experience": "Advanced",
    }
    mapped_level = level_map.get(level, "")
    model_map = {
        "cybersecurity": CybersecurityQuestion_Adv,
        "cybersecurity-adv": CybersecurityQuestion,
        "devops": AdvancedDevOpsQuestion,
        "javascript": JavaScriptQuestion,
        "testing": TestingQuestion,
        "sql": SQLQuestion,
        "python": PythonQuestion,
        "sap": SAPSDQuestion,
    }
    model = model_map.get(language)
    removed_questions = request.session.get('removed_questions', [])
    questions = []
    if model and mapped_level:
        questions = model.objects.filter(difficulty__iexact=mapped_level).exclude(question_id__in=removed_questions)
    return render(request, "assessment_questions.html", {
        "questions": questions,
        "language": language,
        "level": level,
    })

@csrf_exempt
def start_assessment(request, token=None):
    """
    Starts the assessment for a candidate using a unique token.
    This view should NOT require authentication as candidates are not logged in.
    IMPORTANT: This view should never redirect to employer pages.
    """
    if not token:
        token = request.GET.get("token")
 
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
 
    try:
        invite = get_object_or_404(CandidateInvite, token=token)

        # --- Check if token has expired ---
        now = timezone.now()
        if getattr(invite, 'expiry_date', None) and invite.expiry_date < now:
            return render(
                request,
                "automatic_pages/thank_you.html",
                {"message": "This assessment link has expired. Please contact the employer for a new invite."}
            )

        # --- Check scheduled time window ---
        if invite.start_time and invite.end_time:
            if now < invite.start_time:
                return render(
                    request,
                    "automatic_pages/assessment_unavailable.html",
                    {
                        "message": "Assessment not yet available",
                        "start_time": invite.start_time,
                        "end_time": invite.end_time,
                        "time_zone": invite.time_zone or 'UTC'
                    }
                )
            elif now > invite.end_time:
                return render(
                    request,
                    "automatic_pages/assessment_unavailable.html",
                    {
                        "message": "Assessment window has expired",
                        "start_time": invite.start_time,
                        "end_time": invite.end_time,
                        "time_zone": invite.time_zone or 'UTC'
                    }
                )
        else:
            # No scheduled times - assessment not available
            return render(
                request,
                "automatic_pages/assessment_unavailable.html",
                {
                    "message": "Assessment is not scheduled. Please contact the employer.",
                    "start_time": None,
                    "end_time": None,
                    "time_zone": None
                }
            )

        # --- Prevent cross-candidate submission sharing ---
        if invite.submitted:
            response = render(
                request,
                "automatic_pages/thank_you.html",
                {"message": "You have already submitted this assessment."}
            )
            # Add security headers to prevent caching
            response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0, private'
            response['Pragma'] = 'no-cache'
            response['Expires'] = '0'
            response['Clear-Site-Data'] = '"cache", "cookies", "storage"'
            return response

        question_ids_in_order = invite.question_order or []
        assessment_questions = invite.assessment.questions.all()
        questions_dict = {q.id: q for q in assessment_questions}
        questions_in_shuffled_order = [
            questions_dict[qid] for qid in question_ids_in_order if qid in questions_dict
        ]

        # Calculate total time limit
        total_seconds = 0
        for q in questions_in_shuffled_order:
            try:
                if hasattr(q, 'time_limit') and q.time_limit:
                    total_seconds += int(q.time_limit.total_seconds())
                else:
                    total_seconds += 300  # default 5 min
            except (ValueError, TypeError, AttributeError):
                total_seconds += 300

        # Clear employer session if any
        if 'user_email' in request.session:
            del request.session['user_email']

        # Candidate + organization name resolution
        candidate_name = invite.name or "Candidate"
        try:
            detail = CandidateDetail.objects.get(pan_number=invite.pan_number)
            candidate_name = detail.name or candidate_name
        except CandidateDetail.DoesNotExist:
            pass

        organization_name = (
            getattr(invite.employer, "organization_name", None)
            or getattr(getattr(invite.assessment, "employer", None), "organization_name", None)
            or "Our Company"
        )

        # Redirect to welcome page to start the candidate flow
        from django.shortcuts import redirect
        return redirect(f'/welcome/?token={token}&type=assessment')

    except Exception as e:
        return HttpResponse(f"Error starting assessment: {str(e)}", status=500)
 
 
@never_cache
def welcome_view(request):
    token = request.GET.get("token")
    flow_type = request.GET.get("type", "assessment")  # Default to assessment for backward compatibility
    
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)

    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return render(request, "automatic_pages/thank_you.html")

    # Clear employer session if present (for security)
    request.session.pop("user_email", None)

    # ✅ Use the invite instance (row) from the table with fallback to CandidateDetail
    candidate_name = invite.name or None
    if not candidate_name:
        try:
            detail = CandidateDetail.objects.get(pan_number=invite.pan_number)
            candidate_name = detail.name or "Candidate"
        except CandidateDetail.DoesNotExist:
            candidate_name = "Candidate"

    # ✅ Employer name via CandidateInvite.employer -> assessment.employer -> default
    organization_name = None
    if getattr(invite, "employer", None):
        organization_name = getattr(invite.employer, "organization_name", None)
    if not organization_name and getattr(invite, "assessment", None):
        employer_obj = getattr(invite.assessment, "employer", None)
        organization_name = getattr(employer_obj, "organization_name", None)
    if not organization_name:
        organization_name = "Our Company"

    context = {
        "token": token,
        "candidate_name": candidate_name,
        "organization_name": organization_name,
        "flow_type": flow_type,
    }

    response = render(request, "candidate_pages/welcome.html", context)
    response["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response["Pragma"] = "no-cache"
    response["Expires"] = "0"
    return response

@never_cache
def instructions_view(request):
    token = request.GET.get("token")
    flow_type = request.GET.get("type", "assessment")  # Default to assessment for backward compatibility
    
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return render(request, "automatic_pages/thank_you.html")

    # Clear any employer session data that might interfere
    if 'user_email' in request.session:
        del request.session['user_email']

    response = render(request, 'candidate_pages/instructions.html', {'token': token, 'flow_type': flow_type})
    response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@never_cache
def system_setup_view(request):
    token = request.GET.get('token')
    flow_type = request.GET.get("type", "assessment")  # Default to assessment for backward compatibility
    
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return render(request, "automatic_pages/thank_you.html")

    # Clear any employer session data that might interfere
    if 'user_email' in request.session:
        del request.session['user_email']

    response = render(request, 'candidate_pages/system-setup.html', {'token': token, 'flow_type': flow_type})
    response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@never_cache
def join_interview_view(request):
    token = request.GET.get('token')
    flow_type = request.GET.get("type", "assessment")  # Default to assessment for backward compatibility
    
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return render(request, "automatic_pages/thank_you.html")

    # Clear any employer session data that might interfere
    if 'user_email' in request.session:
        del request.session['user_email']

    response = render(request, 'candidate_pages/join-interview.html', {'token': token, 'flow_type': flow_type})
    response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

@csrf_exempt
def verify_email_api(request):
    """
    API endpoint to verify email against the invite.
    Expects JSON: { token, email, fullName }
    Returns JSON: { success: bool, message: str }
    """
    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)
    
    try:
        import json
        data = json.loads(request.body)
        token = data.get('token', '').strip()
        email = data.get('email', '').strip().lower()
        full_name = data.get('fullName', '').strip()
        
        if not token or not email:
            return JsonResponse({'success': False, 'message': 'Token and email are required'}, status=400)
        
        # Check employer app invites
        try:
            invite = CandidateInvite.objects.get(token=token)
            
            # Verify email matches (case-insensitive)
            if invite.email.lower() == email:
                # Update name if provided
                if full_name:
                    invite.name = full_name
                    invite.save()
                
                return JsonResponse({
                    'success': True, 
                    'message': 'Email verified successfully'
                })
            else:
                return JsonResponse({
                    'success': False, 
                    'message': f'Email does not match the invited email. Expected: {invite.email}'
                })
        except CandidateInvite.DoesNotExist:
            pass
        
        return JsonResponse({
            'success': False, 
            'message': 'Invalid or expired token'
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False, 
            'message': f'Verification error: {str(e)}'
        }, status=500)

@csrf_exempt
def verify_pan_api(request):
    """
    API endpoint to verify PAN card against the invite.
    Expects JSON: { token, panNumber }
    Returns JSON: { success: bool, message: str }
    """
    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)
    
    try:
        import json
        import re
        data = json.loads(request.body)
        token = data.get('token', '').strip()
        pan_number = data.get('panNumber', '').strip().upper()
        
        if not token or not pan_number:
            return JsonResponse({'success': False, 'message': 'Token and PAN number are required'}, status=400)
        
        # Validate PAN format
        pan_pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$'
        if not re.match(pan_pattern, pan_number):
            return JsonResponse({
                'success': False, 
                'message': 'Invalid PAN format. Please enter a valid PAN number (e.g., ABCDE1234F)'
            })
        
        # Check employer app invites
        try:
            invite = CandidateInvite.objects.get(token=token)
            
            # Verify PAN matches (case-insensitive)
            if invite.pan_number and invite.pan_number.upper() == pan_number:
                return JsonResponse({
                    'success': True, 
                    'message': 'PAN card verified successfully'
                })
            else:
                return JsonResponse({
                    'success': False, 
                    'message': f'PAN number does not match the invited candidate. Expected: {invite.pan_number}'
                })
        except CandidateInvite.DoesNotExist:
            pass
        
        return JsonResponse({
            'success': False, 
            'message': 'Invalid or expired token'
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False, 
            'message': f'Verification error: {str(e)}'
        }, status=500)

def candidate_assessment(request):
    token = request.GET.get("token")
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)

    invite = get_object_or_404(CandidateInvite, token=token)
    if invite.submitted:
        response = render(request, "automatic_pages/thank_you.html", {
            "message": "You have already submitted this assessment.",
            "token": token
        })
        # Add security headers to prevent caching
        response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0, private'
        response['Pragma'] = 'no-cache'
        response['Expires'] = '0'
        response['Clear-Site-Data'] = '"cache", "cookies", "storage"'
        return response

    # Clear any employer session data that might interfere
    if 'user_email' in request.session:
        del request.session['user_email']

    question_ids_in_order = invite.question_order
    assessment = invite.assessment
    
    # Check if this is a manual assessment with Question objects
    questions = list(assessment.questions.all())
    
    if questions:
        # Manual assessment - use Question objects
        # Prepare questions with options and correct answers for template compatibility
        prepared_questions = []
        for q in questions:
            if q.id in question_ids_in_order:  # Only include questions in the order
                # Get options for this question
                options = list(q.options.all())
                # Get correct answer indices
                correct_answers = [i for i, opt in enumerate(options) if opt.is_correct]
                
                # Create a question object with the expected attributes
                question_data = {
                    'id': q.id,
                    'question_text_full': q.question_text,
                    'question_type': q.question_type,
                    'topic': q.topic,
                    'difficulty': q.difficulty,
                    'depth_of_knowledge': q.depth_of_knowledge,
                    'domain': q.domain,
                    'points': str(q.points),
                    'time': str(q.time_limit.total_seconds() // 60) if q.time_limit else '5',
                    'options': options,  # Pass the actual Option objects instead of just text
                    'correct_answers': correct_answers,
                }
                prepared_questions.append(question_data)
        
        # Sort questions according to the order in question_ids_in_order
        question_dict = {q['id']: q for q in prepared_questions}
        questions_in_shuffled_order = [question_dict[qid] for qid in question_ids_in_order if qid in question_dict]
        
        total_seconds = sum(q.time_limit.total_seconds() if q.time_limit else 0 for q in questions)
        # Keep DB total_time aligned with displayed total
        _recompute_and_save_total_time(assessment)
        
        response = render(request, "automatic_pages/candidate_assessment.html", {
            "questions": questions_in_shuffled_order,
            "total_seconds": total_seconds,
            "token": token,
            "assessment": assessment
        })
        
        # Enhanced security headers to prevent caching and ensure security
        response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0, private'
        response['Pragma'] = 'no-cache'
        response['Expires'] = '0'
        response['X-Frame-Options'] = 'SAMEORIGIN'
        response['X-Content-Type-Options'] = 'nosniff'
        response['X-XSS-Protection'] = '1; mode=block'
        response['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        response['Clear-Site-Data'] = '"cache", "cookies", "storage"'
        
        return response
    else:
        # Automatic assessment - get questions from specific models based on language
        language = assessment.language
        level = assessment.level
        
        # Map language to model
        model_map = {
            "cybersecurity": CybersecurityQuestion,
            "cybersecurity-adv": CybersecurityQuestion_Adv,
            "devops": AdvancedDevOpsQuestion,
            "javascript": JavaScriptQuestion,
            "testing": TestingQuestion,
            "sql": SQLQuestion,
            "python": PythonQuestion,
            "sap": SAPSDQuestion,
        }
        
        # Map level to difficulty
        level_map = {
            "fresher": "Beginner",
            "intermediate": "Intermediate", 
            "experience": "Advanced",
        }
        
        # Handle case where language might be None
        language_lower = safe_lower(language)
        model = model_map.get(language_lower)
        mapped_level = level_map.get(level, "")
        
        if model and mapped_level:
            # Get questions from the specific model
            questions = list(model.objects.filter(difficulty__iexact=mapped_level))
            
            # Ensure all questions have options as lists
            prepared_questions = []
            for q in questions:
                if q.question_id in question_ids_in_order:  # Only include questions in the order
                    # Ensure options is a list
                    if hasattr(q, 'options'):
                        if isinstance(q.options, list):
                            options = q.options
                        else:
                            # Convert to list if it's not already
                            options = list(q.options) if hasattr(q.options, '__iter__') else []
                    else:
                        options = []
                    
                    # Ensure correct_answers is a list
                    if hasattr(q, 'correct_answers'):
                        if isinstance(q.correct_answers, list):
                            correct_answers = q.correct_answers
                        else:
                            # Convert to list if it's not already
                            correct_answers = list(q.correct_answers) if hasattr(q.correct_answers, '__iter__') else []
                    else:
                        correct_answers = []
                    
                    # Get question text with fallback
                    question_text = q.question_text_full
                    if not question_text:
                        question_text = getattr(q, 'question_text', '')
                    if not question_text:
                        question_text = getattr(q, 'text', '')
                    if not question_text:
                        question_text = f"Question {len(assessment.questions.all()) + 1} - Please provide question text"

                    # Map question_type to fit the Question model's constraints
                    question_type_mapping = {
                        'Multiple Choice': 'MCQ',
                        'Multiple Selection': 'MSQ',
                        'Text Entry': 'Text',
                        'Coding': 'Code',
                        'File Upload': 'Upload',
                        'True or False': 'MCQ',
                    }
                    mapped_question_type = question_type_mapping.get(getattr(q, 'question_type', ''), 'MCQ')

                    # Map domain to fit the Question model's constraints
                    domain_mapping = {
                        'JavaScript': 'TECH',
                        'Python': 'TECH',
                        'SQL': 'TECH',
                        'SAP SD': 'TECH',
                        'Test Design Strategy': 'TECH',
                        'Quality Terminology': 'TECH',
                        'Test Design Techniques': 'TECH',
                        'Agile Testing': 'TECH',
                        'Risk Management': 'TECH',
                        'Test Management': 'TECH',
                        'Usability Testing': 'TECH',
                        'Test Estimation': 'TECH',
                        'Defect Management': 'TECH',
                        'Test Levels': 'TECH',
                        'Cross-Browser Testing': 'TECH',
                        'Localization Testing': 'TECH',
                        'Test Metrics': 'TECH',
                        'Test Types': 'TECH',
                        'Risk-Based Testing': 'TECH',
                        'Testing Principles': 'TECH',
                    }
                    mapped_domain = domain_mapping.get(getattr(q, 'domain', ''), 'TECH')

                    # Map depth_of_knowledge to fit the Question model's constraints
                    depth_mapping = {
                        'Recall & Reproduction': 'Recall',
                        'Conceptual Understanding': 'Skill',
                        'Skill/Concept': 'Skill',
                        'Application': 'Skill',
                        'Analysis': 'Strategic',
                        'Strategic Thinking': 'Strategic',
                        'Extended Thinking': 'Extended',
                    }
                    mapped_depth = depth_mapping.get(getattr(q, 'depth_of_knowledge', ''), 'Skill')

                    # Parse time from the question to a timedelta
                    try:
                        time_parts = getattr(q, 'time', None)
                        if isinstance(time_parts, str):
                            parts = time_parts.split('-') if time_parts else ['5', '0']
                            minutes = int(parts[0]) if len(parts) > 0 else 5
                            seconds = int(parts[1]) if len(parts) > 1 else 0
                        else:
                            minutes = int(float(time_parts)) if time_parts is not None else 5
                            seconds = 0
                        time_limit = timedelta(minutes=minutes, seconds=seconds)
                    except Exception:
                        time_limit = timedelta(minutes=5)

                    # Create the question
                    question = Question.objects.create(
                        assessment=assessment,
                        question_text=question_text,
                        topic=q.topic,
                        question_type=mapped_question_type,
                        difficulty=q.difficulty,
                        depth_of_knowledge=mapped_depth,
                        domain=mapped_domain,
                        time_limit=time_limit,
                        points=int(q.points) if q.points.isdigit() else 2,
                    )
                    
                    # Create options for the question
                    if q.options:
                        for idx, option_text in enumerate(q.options):
                            is_correct = idx in q.correct_answers if q.correct_answers else False
                            Option.objects.create(
                                question=question,
                                text=option_text,
                                is_correct=is_correct
                            )
            
            # Calculate total time
            total_seconds = 0
            for q in questions:
                try:
                    total_seconds += int(float(q.time)) * 60
                except (ValueError, TypeError):
                    total_seconds += 60 # Default time if not specified

            response = render(request, "automatic_pages/candidate_assessment.html", {
                "questions": questions_in_shuffled_order,
                "total_seconds": total_seconds,
                "token": token,
                "assessment": assessment
            })
            
            # Enhanced security headers to prevent caching and ensure security
            response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0, private'
            response['Pragma'] = 'no-cache'
            response['Expires'] = '0'
            response['X-Frame-Options'] = 'SAMEORIGIN'
            response['X-Content-Type-Options'] = 'nosniff'
            response['X-XSS-Protection'] = '1; mode=block'
            response['Referrer-Policy'] = 'strict-origin-when-cross-origin'
            response['Clear-Site-Data'] = '"cache", "cookies", "storage"'
            
            return response
        else:
            return HttpResponse("Assessment configuration error. Please contact administrator.", status=500)


@csrf_exempt
def delete_selected_questions(request):
    """
    Removes selected questions from the current session's assessment creation flow.
    Also updates the assessment in the database to reflect the removed questions.
    """
    if request.method == "POST":
        ids_to_remove = request.POST.getlist("selected_questions")
        language = request.POST.get("language", "").lower()
        level = request.POST.get("level", "")

        mapped_level = LEVEL_MAP.get(level, "")
        model = MODEL_MAP.get(language)

        removed_questions = request.session.get('removed_questions', [])
        removed_questions.extend(qid for qid in ids_to_remove if qid not in removed_questions)
        request.session['removed_questions'] = removed_questions

        # Update the assessment in the database
        assessment_name = request.session.get('assessment_name')
        if assessment_name:
            try:
                # Get the most recent assessment with this name to handle duplicates
                assessment = Assessment.objects.filter(name=assessment_name).order_by('-id').first()
                if not assessment:
                    print(f"Assessment '{assessment_name}' not found")
                    return redirect('dashboard_page')
                
                # Get the remaining questions (not removed)
                if model and mapped_level:
                    remaining_questions = model.objects.filter(
                        difficulty__iexact=mapped_level
                    ).exclude(question_id__in=removed_questions)
                    
                    # Clear existing questions and recreate with remaining ones
                    assessment.questions.all().delete()
                    
                    for q in remaining_questions:
                        # Parse time from the question
                        try:
                            time_parts = q.time.split('-') if q.time else ['5', '0']
                            minutes = int(time_parts[0]) if len(time_parts) > 0 else 5
                            seconds = int(time_parts[1]) if len(time_parts) > 1 else 0
                            time_limit = timedelta(minutes=minutes, seconds=seconds)
                        except (ValueError, AttributeError):
                            time_limit = timedelta(minutes=5)
                        
                        # Map question_type to fit the Question model's constraints
                        question_type_mapping = {
                            'Multiple Choice': 'MCQ',
                            'Multiple Selection': 'MSQ',
                            'Text Entry': 'Text',
                            'Coding': 'Code',
                            'File Upload': 'Upload',
                        }
                        mapped_question_type = question_type_mapping.get(q.question_type, 'MCQ')
                        
                        # Map domain to fit the Question model's constraints
                        domain_mapping = {
                            'JavaScript': 'TECH',
                            'Python': 'TECH',
                            'SQL': 'TECH',
                            'SAP SD': 'TECH',
                            'Test Design Strategy': 'TECH',
                            'Quality Terminology': 'TECH',
                            'Test Design Techniques': 'TECH',
                            'Agile Testing': 'TECH',
                            'Risk Management': 'TECH',
                            'Test Management': 'TECH',
                            'Usability Testing': 'TECH',
                            'Test Estimation': 'TECH',
                            'Defect Management': 'TECH',
                            'Test Levels': 'TECH',
                            'Cross-Browser Testing': 'TECH',
                            'Localization Testing': 'TECH',
                            'Test Metrics': 'TECH',
                            'Test Types': 'TECH',
                            'Risk-Based Testing': 'TECH',
                            'Testing Principles': 'TECH',
                        }
                        mapped_domain = domain_mapping.get(q.domain, 'TECH')
                        
                        # Map depth_of_knowledge to fit the Question model's constraints
                        depth_mapping = {
                            'Recall & Reproduction': 'Recall',
                            'Conceptual Understanding': 'Skill',
                            'Skill/Concept': 'Skill',
                            'Application': 'Skill',
                            'Analysis': 'Strategic',
                            'Strategic Thinking': 'Strategic',
                            'Extended Thinking': 'Extended',
                        }
                        mapped_depth = depth_mapping.get(q.depth_of_knowledge, 'Skill')
                        
                        # Create the question
                        question = Question.objects.create(
                            assessment=assessment,
                            question_text=q.question_text_full,
                            topic=q.topic,
                            question_type=mapped_question_type,
                            difficulty=q.difficulty,
                            depth_of_knowledge=mapped_depth,
                            domain=mapped_domain,
                            time_limit=time_limit,
                            points=int(q.points) if q.points.isdigit() else 2,
                        )
                        
                        # Create options for the question
                        if q.options:
                            for idx, option_text in enumerate(q.options):
                                is_correct = idx in q.correct_answers if q.correct_answers else False
                                Option.objects.create(
                                    question=question,
                                    text=option_text,
                                    is_correct=is_correct
                                )
            except Assessment.DoesNotExist:
                pass  # Assessment doesn't exist yet, which is fine

        questions = []
        if model and mapped_level:
            questions = model.objects.filter(difficulty__iexact=mapped_level).exclude(question_id__in=removed_questions)

        return render(request, "assessment_questions.html", {
            "questions": questions,
            "language": language,
            "level": level,
        })
    return redirect('dashboard_page')

from django.utils import timezone
from datetime import timedelta
import uuid, random, json
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
from django.shortcuts import get_object_or_404, render, redirect
 
TOKEN_VALIDITY_HOURS = 24  # Token valid for 24 hours
 
@csrf_exempt
def add_candidate(request):
    if request.method != "POST":
        return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)
 
    try:
        data = json.loads(request.body)
        name = data.get("name")
        email = data.get("email")
        pan_number = data.get("pan_number")
        phone = data.get("phone", "")
        start_time_str = data.get("start_time")
        end_time_str = data.get("end_time")
        time_zone = data.get("time_zone", "Asia/Kolkata")
 
        print(f"DEBUG add_candidate: Received data - name: {name}, email: {email}, pan: {pan_number}")
        print(f"DEBUG add_candidate: start_time: {start_time_str}, end_time: {end_time_str}, time_zone: {time_zone}")
        
        assessment_name = request.session.get('assessment_name')
        print(f"DEBUG add_candidate: assessment_name from session: {assessment_name}")
        
        if not assessment_name:
            return JsonResponse({"success": False, "error": "Assessment not found in session."})
 
        if not all([name, email, pan_number]):
            return JsonResponse({"success": False, "error": "Missing required candidate data."})
        
        # Parse scheduled times
        start_time = None
        end_time = None
        if start_time_str and end_time_str:
            try:
                import pytz
                tz = pytz.timezone(time_zone)
                
                print(f"DEBUG add_candidate: Parsing times - start_time_str: '{start_time_str}', end_time_str: '{end_time_str}'")
                
                # Parse datetime-local format (YYYY-MM-DDTHH:MM)
                start_time = tz.localize(datetime.strptime(start_time_str, "%Y-%m-%dT%H:%M"))
                end_time = tz.localize(datetime.strptime(end_time_str, "%Y-%m-%dT%H:%M"))
                
                # Convert to UTC for storage
                start_time = start_time.astimezone(pytz.UTC)
                end_time = end_time.astimezone(pytz.UTC)
                
                print(f"DEBUG add_candidate: Parsed scheduled times - start: {start_time}, end: {end_time}")
            except Exception as e:
                print(f"DEBUG add_candidate: Error parsing scheduled times: {e}")
                return JsonResponse({"success": False, "error": f"Invalid scheduled time format: {str(e)}"})
        else:
            print(f"DEBUG add_candidate: Missing times - start_time_str: '{start_time_str}', end_time_str: '{end_time_str}'")
            return JsonResponse({"success": False, "error": "Scheduled start and end times are required."})
 
        # Get the most recent assessment with this name to handle duplicates
        assessment = Assessment.objects.filter(name=assessment_name).order_by('-id').first()
        print(f"DEBUG add_candidate: Found assessment: {assessment}")
        if not assessment:
            return JsonResponse({"success": False, "error": "Assessment not found."}, status=404)
 
        # Employer from session
        user_email = request.session.get('user_email')
        print(f"DEBUG add_candidate: user_email from session: {user_email}")
        if not user_email:
            return JsonResponse({"success": False, "error": "Not authenticated."}, status=401)
        employer = get_object_or_404(Employer, email=user_email)
        print(f"DEBUG add_candidate: Found employer: {employer.email}")
 
        # Save/update candidate details separately
        CandidateDetail.objects.update_or_create(
            pan_number=pan_number,
            defaults={'name': name, 'email': email, 'phone': phone}
        )
        print(f"DEBUG add_candidate: Saved/updated candidate details for PAN: {pan_number}")
 
        # Prepare questions
        assessment_questions = assessment.questions.all()
        print(f"DEBUG add_candidate: Found {assessment_questions.count()} questions for assessment")
        if not assessment_questions:
            return JsonResponse({"success": False, "error": f"No questions found for assessment '{assessment_name}'."})
 
        question_ids = list(assessment_questions.values_list('id', flat=True))
        jumbled_questions = random.sample(question_ids, len(question_ids))
        now = timezone.now()
 
        expired = False
        
        # Check for existing invite with this PAN (across all assessments due to unique constraint)
        invite = CandidateInvite.objects.filter(pan_number=pan_number).first()
        
        print(f"DEBUG add_candidate: Existing invite for PAN {pan_number}: {invite}")
        if invite:
            print(f"DEBUG add_candidate: Existing invite assessment: {invite.assessment.name}, Current assessment: {assessment.name}")
            # Check if it's for the same assessment
            if invite.assessment == assessment:
                # Case 1: Same assessment, invite still valid → block duplicate
                if invite.expiry_date and invite.expiry_date > now:
                    return JsonResponse({
                        "success": False,
                        "error": "Candidate already invited to this assessment and the invite is still valid.",
                        "expired": False
                    }, status=400)

                # Case 2: Same assessment, invite expired → refresh token
                expired = True
                invite.token = str(uuid.uuid4())
                invite.expiry_date = now + timedelta(hours=TOKEN_VALIDITY_HOURS)
                invite.submitted = False
                invite.name = name
                invite.email = email
                invite.employer = employer
                invite.question_order = jumbled_questions
                invite.start_time = start_time
                invite.end_time = end_time
                invite.time_zone = time_zone
                invite.save()
            else:
                # Case 3: Different assessment → update to new assessment
                invite.assessment = assessment
                invite.token = str(uuid.uuid4())
                invite.expiry_date = now + timedelta(hours=TOKEN_VALIDITY_HOURS)
                invite.submitted = False
                invite.name = name
                invite.email = email
                invite.employer = employer
                invite.question_order = jumbled_questions
                invite.start_time = start_time
                invite.end_time = end_time
                invite.time_zone = time_zone
                invite.save()
        else:
            # Case 4: No invite exists → create new one
            invite = CandidateInvite.objects.create(
                pan_number=pan_number,
                name=name,
                email=email,
                employer=employer,
                assessment=assessment,
                question_order=jumbled_questions,
                token=str(uuid.uuid4()),
                expiry_date=now + timedelta(hours=TOKEN_VALIDITY_HOURS),
                submitted=False,
                start_time=start_time,
                end_time=end_time,
                time_zone=time_zone
            )
 
        return JsonResponse({
            "success": True,
            "token": invite.token,
            "expired": expired,  # 🔑 new flag
            "start_time": start_time_str,  # Return original format for frontend
            "end_time": end_time_str,      # Return original format for frontend
            "time_zone": time_zone,
            "message": "Candidate invite refreshed successfully." if expired else "Candidate invite created successfully."
        })
 
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)})
 
@never_cache
def invite_candidates_view(request):
    """
    Renders the page where candidates can be added and invited.
    """
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')

    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    # Format datetime for display
    def format_date_for_display(dt):
        day = dt.day
        month = dt.strftime('%b')
        hours = dt.hour
        minutes = dt.minute
        ampm = 'PM' if hours >= 12 else 'AM'
        formatted_hours = hours % 12 if hours % 12 != 0 else 12
        formatted_minutes = f'{minutes:02d}'
        return f"{day} {month} at {formatted_hours}:{formatted_minutes} {ampm}"

    # Try to get scheduled dates from GET params (if present)
    start_time_str = request.GET.get('scheduled_start')
    end_time_str = request.GET.get('scheduled_end')
    tz_str = request.GET.get('timezone') or 'Asia/Kolkata'
    import pytz
    tz = pytz.timezone(tz_str)
    def parse_datetime_flexible(dt_str):
        if not dt_str:
            return None
        try:
            return tz.localize(datetime.strptime(dt_str, "%Y-%m-%dT%H:%M"))
        except Exception:
            pass
        try:
            return tz.localize(datetime.strptime(dt_str, "%b %d, %Y, %I:%M %p"))
        except Exception:
            pass
        return None

    start_dt = parse_datetime_flexible(start_time_str)
    end_dt = parse_datetime_flexible(end_time_str)
    if start_dt and end_dt:
        access_date_from = format_date_for_display(start_dt)
        access_date_till = f"{format_date_for_display(end_dt)} (IST)"
    else:
        # No scheduled times - set empty values
        access_date_from = ""
        access_date_till = ""
   
    # Get assessment name from URL parameter or session
    assessment_name = request.GET.get('assessment_name') or request.session.get('assessment_name', 'N/A')
   
    # Store the assessment name in session for later use
    if request.GET.get('assessment_name'):
        request.session['assessment_name'] = assessment_name
   
    removed_questions = request.session.get('removed_questions', [])
 
    try:
        # Fetch the specific assessment and compute details from its linked questions
        # Handle multiple assessments with the same name by getting the most recent one
        assessment = Assessment.objects.filter(name=assessment_name).order_by('-id').first()
        if not assessment:
            return render(request, 'InviteCandidates.html', {
                'employer': employer,
                'error': f"Assessment '{assessment_name}' not found."
            })
 
        questions_qs = assessment.questions.all()
        num_questions = questions_qs.count()
 
        total_seconds = 0
        for q in questions_qs:
            try:
                # Question.time_limit is a DurationField
                total_seconds += int(q.time_limit.total_seconds()) if q.time_limit else 0
            except (ValueError, TypeError, AttributeError):
                # If anything goes wrong, skip adding time for that question
                pass
        # total duration across questions in minutes
        time_limit_minutes = int(total_seconds // 60) if total_seconds else 0
        time_limit = f"{time_limit_minutes} minutes" if time_limit_minutes else "N/A"
 
    except Exception:
        num_questions = 0
        time_limit_minutes = 0
        time_limit = "N/A"
 
    return render(request, 'InviteCandidates.html', {
        'employer': employer,
        'assessment_name': assessment_name,
        'number_of_questions': num_questions,
    'time_limit': time_limit,
    'time_limit_minutes': time_limit_minutes,
        'start_time': access_date_from,
        'end_time': access_date_till,
    })


def classic_question_type(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'classic_question_type.html', {"employer": employer})

def assessment_page(request):
    return render(request, 'AssessmentPage.html')


@csrf_exempt
def check_answers(request):
    """
    Checks the answers submitted by a candidate during an assessment.
    This view is now stateless and relies only on the token.
    """
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            user_answers = data.get("answers", [])
            question_ids = data.get("question_ids", [])
            token = data.get("token")

            # If token is missing, treat as preview mode
            if not token:
                # Use session context for preview
                assessment_name = request.session.get('assessment_name')
                language = request.session.get('assessment_language')
                level = request.session.get('assessment_level')
                removed_questions = request.session.get('removed_questions', [])

                mapped_level = LEVEL_MAP.get(level, "")
                model = MODEL_MAP.get(language.lower()) if language else None

                if not model or not mapped_level:
                    return JsonResponse({"error": "Preview context not found."}, status=400)

                questions = {str(q.question_id): q for q in model.objects.filter(
                    difficulty__iexact=mapped_level
                ).exclude(
                    question_id__in=removed_questions
                ).filter(question_id__in=question_ids)}

            else:
                # Use token for real assessment
                try:
                    invite = CandidateInvite.objects.select_related('assessment').get(token=token)
                except CandidateInvite.DoesNotExist:
                    return JsonResponse({"error": "Invalid assessment session."}, status=404)

                # Prevent double submission
                if invite.submitted:
                    return JsonResponse({"error": "Assessment already submitted."}, status=403)

                # Use the same model as candidate_assessment view (Assessment's Question model)
                questions = {str(q.id): q for q in invite.assessment.questions.filter(id__in=question_ids)}

            results = []
            correct_answers_for_response = []

            # Save answers only if token is present (real assessment)
            if token:
                # invite already fetched above
                for idx, (ua, qid) in enumerate(zip(user_answers, question_ids)):
                    q = questions.get(str(qid))
                    if not q:
                        results.append(False)
                        correct_answers_for_response.append("N/A")
                        continue

                    # Handle correct answers for Assessment's Question model
                    # Get correct options from the related Option model
                    correct_options = q.options.filter(is_correct=True)
                    correct_answer_ids = [str(opt.id) for opt in correct_options]
                    
                    # Handle different question types
                    if q.question_type == "MSQ":  # Multiple Selection Question
                        # Convert user's answers from indices to option IDs for comparison
                        user_answer_ids = []
                        if ua is not None and ua != "" and isinstance(ua, list):
                            try:
                                # Get all options ordered by ID
                                all_options = list(q.options.all().order_by('id'))
                                for answer_index in ua:
                                    if 0 <= int(answer_index) < len(all_options):
                                        user_answer_ids.append(str(all_options[int(answer_index)].id))
                            except (ValueError, IndexError):
                                pass
                        
                        # Check if all correct answers are selected and no incorrect ones
                        correct_selected = set(user_answer_ids).intersection(set(correct_answer_ids))
                        incorrect_selected = set(user_answer_ids) - set(correct_answer_ids)
                        is_correct = len(correct_selected) == len(correct_answer_ids) and len(incorrect_selected) == 0
                        
                        # Store the answer as JSON string for multiple selection
                        candidate_option_value = json.dumps(ua) if ua else ""
                        
                    else:  # Single selection questions (MCQ, etc.)
                        # Convert user's answer from index to option ID for comparison
                        user_answer_id = None
                        if ua is not None and ua != "":
                            try:
                                # Get the option at the specified index
                                all_options = list(q.options.all().order_by('id'))
                                if 0 <= int(ua) < len(all_options):
                                    user_answer_id = str(all_options[int(ua)].id)
                            except (ValueError, IndexError):
                                pass
                        
                        is_correct = user_answer_id in correct_answer_ids if user_answer_id else False
                        candidate_option_value = str(ua) if ua is not None else ""
                    
                    results.append(is_correct)

                    # Get correct option texts
                    correct_texts = [opt.text for opt in correct_options]
                    correct_answers_for_response.append(", ".join(correct_texts) if correct_texts else "N/A")

                    CandidateAnswer.objects.create(
                        candidate_invite=invite,
                        question_id=qid,
                        question_order=idx + 1,
                        candidate_option=candidate_option_value,
                        correct_options=correct_answer_ids,
                        is_correct=is_correct
                    )
                # Mark as submitted after saving all answers
                invite.submitted = True
                invite.save()
            else:
                # Preview mode: just calculate results, don't save
                for idx, (ua, qid) in enumerate(zip(user_answers, question_ids)):
                    q = questions.get(str(qid))
                    if not q:
                        results.append(False)
                        correct_answers_for_response.append("N/A")
                        continue

                    # Handle correct answers for Assessment's Question model
                    # Get correct options from the related Option model
                    correct_options = q.options.filter(is_correct=True)
                    correct_answer_ids = [str(opt.id) for opt in correct_options]
                    
                    # Handle different question types
                    if q.question_type == "MSQ":  # Multiple Selection Question
                        # Convert user's answers from indices to option IDs for comparison
                        user_answer_ids = []
                        if ua is not None and ua != "" and isinstance(ua, list):
                            try:
                                # Get all options ordered by ID
                                all_options = list(q.options.all().order_by('id'))
                                for answer_index in ua:
                                    if 0 <= int(answer_index) < len(all_options):
                                        user_answer_ids.append(str(all_options[int(answer_index)].id))
                            except (ValueError, IndexError):
                                pass
                        
                        # Check if all correct answers are selected and no incorrect ones
                        correct_selected = set(user_answer_ids).intersection(set(correct_answer_ids))
                        incorrect_selected = set(user_answer_ids) - set(correct_answer_ids)
                        is_correct = len(correct_selected) == len(correct_answer_ids) and len(incorrect_selected) == 0
                        
                    else:  # Single selection questions (MCQ, etc.)
                        # Convert user's answer from index to option ID for comparison
                        user_answer_id = None
                        if ua is not None and ua != "":
                            try:
                                # Get the option at the specified index
                                all_options = list(q.options.all().order_by('id'))
                                if 0 <= int(ua) < len(all_options):
                                    user_answer_id = str(all_options[int(ua)].id)
                            except (ValueError, IndexError):
                                pass
                        
                        is_correct = user_answer_id in correct_answer_ids if user_answer_id else False
                    
                    results.append(is_correct)

                    # Get correct option texts
                    correct_texts = [opt.text for opt in correct_options]
                    correct_answers_for_response.append(", ".join(correct_texts) if correct_texts else "N/A")

            return JsonResponse({"results": results, "correct_answers": correct_answers_for_response})
        except Exception as e:
            import traceback
            print("ERROR in check_answers:", e)
            traceback.print_exc()
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "Invalid request method"}, status=405)

@csrf_exempt
def send_invite_email(request):
    """
    Sends invitation emails by retrieving the pre-existing invite and its token.
    The URL will be in the format: http://localhost:8000/start-assessment/?token={{token}}
    """
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            candidates_data = data.get("candidates", [])
            assessment_name = data.get("assessment_name", "")
            email_content_template = data.get("email_content", "")
            
            print(f"DEBUG send_invite_email: Received {len(candidates_data)} candidates")
            print(f"DEBUG send_invite_email: Assessment name: {assessment_name}")
 
            # Handle multiple assessments with the same name by getting the most recent one
            try:
                assessments = Assessment.objects.filter(name=assessment_name).order_by('-id')
                print(f"DEBUG send_invite_email: Found {assessments.count()} assessments with name '{assessment_name}'")
                assessment = assessments.first()
                if not assessment:
                    return JsonResponse({"success": False, "error": f"Assessment '{assessment_name}' not found."}, status=404)
                print(f"DEBUG send_invite_email: Using assessment ID: {assessment.id}, created at: {assessment.created_at}")
            except Exception as e:
                return JsonResponse({"success": False, "error": f"Error finding assessment: {str(e)}"}, status=500)
 
            for candidate in candidates_data:
                pan = candidate.get("pan_number", "")
                name = candidate.get("name", "")
                email = candidate.get("email", "")
                # Get individual email content for this candidate if provided
                candidate_email_content = candidate.get("email_content", email_content_template)
                
                print(f"DEBUG send_invite_email: Processing candidate {name} (PAN: {pan})")
                print(f"DEBUG send_invite_email: Candidate payload: {candidate}")
                print(f"DEBUG send_invite_email: Token from payload: {candidate.get('token', 'NOT PROVIDED')}")
                print(f"DEBUG send_invite_email: Has individual email content: {bool(candidate_email_content != email_content_template)}")

                try:
                    invite = CandidateInvite.objects.get(pan_number=pan, assessment=assessment)
                    # Use token from candidate payload if provided, otherwise use the one from database
                    payload_token = candidate.get("token")
                    if payload_token and payload_token.strip():
                        token = payload_token
                        print(f"DEBUG send_invite_email: Using token from payload: {token}")
                    else:
                        token = invite.token
                        print(f"DEBUG send_invite_email: Using token from database: {token}")
                    jumbled_questions = invite.question_order
                    print(f"DEBUG send_invite_email: Found invite in DB - start_time={invite.start_time}, end_time={invite.end_time}")
                    print(f"DEBUG send_invite_email: Database token: {invite.token}")
                    print(f"DEBUG send_invite_email: Final token being used: {token}")
                except CandidateInvite.DoesNotExist:
                    return JsonResponse({"success": False, "error": f"No invitation found for PAN {pan}. Please add the candidate first."})
               
                # --- Use scheduled times from payload if provided, else from CandidateInvite, else fallback ---
                import pytz
                tz_str = candidate.get("time_zone") or getattr(invite, "time_zone", None) or "Asia/Kolkata"
                tz = pytz.timezone(tz_str)
                start_time_str = candidate.get("start_time")
                end_time_str = candidate.get("end_time")
                def parse_datetime_flexible(dt_str):
                    if not dt_str:
                        return None
                    import pytz
                    from datetime import datetime
                    # Try ISO format without seconds and timezone
                    try:
                        if 'T' in dt_str and len(dt_str) == 16:
                            # Format: YYYY-MM-DDTHH:mm
                            dt = datetime.strptime(dt_str, "%Y-%m-%dT%H:%M")
                            return tz.localize(dt)
                        # Try ISO format with seconds
                        if 'T' in dt_str and len(dt_str) == 19:
                            # Format: YYYY-MM-DDTHH:mm:ss
                            dt = datetime.strptime(dt_str, "%Y-%m-%dT%H:%M:%S")
                            return tz.localize(dt)
                    except Exception:
                        pass
                    # Fallback to Django's parse_datetime
                    from django.utils.dateparse import parse_datetime
                    dt = parse_datetime(dt_str)
                    if dt:
                        if timezone.is_naive(dt):
                            dt = tz.localize(dt)
                        else:
                            dt = dt.astimezone(tz)
                        return dt
                    return None

                start_time = parse_datetime_flexible(start_time_str)
                end_time = parse_datetime_flexible(end_time_str)

                print(f"DEBUG: Candidate {name} start_time_str={start_time_str} end_time_str={end_time_str}")
                print(f"DEBUG: Parsed from payload: start_time={start_time} end_time={end_time}")

                # If not provided in payload, use from DB
                if not start_time:
                    start_time = getattr(invite, "start_time", None)
                    print(f"DEBUG: Fallback to DB start_time={start_time}")
                if not end_time:
                    end_time = getattr(invite, "end_time", None)
                    print(f"DEBUG: Fallback to DB end_time={end_time}")

                # Check if scheduled times are available
                if not start_time or not end_time:
                    print("DEBUG: No scheduled times available - assessment cannot be accessed.")
                    return JsonResponse({"success": False, "error": "Assessment must have scheduled start and end times."})
                else:
                    print(f"DEBUG: Using scheduled times - start_time={start_time}, end_time={end_time}")
                    
                time_limit = len(jumbled_questions)  # number of questions
                time_limit_minutes = time_limit  # for display purposes

                candidate_name = invite.name or name or "Candidate"
                employer_obj = invite.employer or assessment.employer
                organization_name = getattr(employer_obj, "organization_name", None) or "Our Company"
                employer_name = (
                    (employer_obj.first_name + (f" {employer_obj.last_name}" if employer_obj.last_name else "")) if employer_obj else ""
                )

                print(f"DEBUG: FINAL EMAIL PAN={pan} start_time={start_time} end_time={end_time}")
                
                # Convert UTC times back to local timezone for display
                import pytz
                local_tz = pytz.timezone(tz_str)
                
                if hasattr(start_time, 'astimezone'):
                    display_start = start_time.astimezone(local_tz)
                else:
                    display_start = start_time
                    
                if hasattr(end_time, 'astimezone'):
                    display_end = end_time.astimezone(local_tz)
                else:
                    display_end = end_time
                
                print(f"DEBUG: Display times - start={display_start}, end={display_end}")
                
                # Always use parsed start_time and end_time (scheduled or fallback)
                context = {
                    "candidate_name": candidate_name,
                    "employer_name": employer_name,
                    "assessment_name": assessment_name,
                    "token": token,
                    "company_name": organization_name,
                    "number_of_questions": time_limit_minutes,  # number of questions
                    "start_time": display_start.strftime("%d %b at %I:%M %p"),
                    "end_time": display_end.strftime("%d %b at %I:%M %p (IST)"),
                    "time_limit": f"{time_limit_minutes} minutes",  # use question count as time limit
                    "id_proof_instruction": "Please have a valid ID proof ready for verification.",
                    "contact_us_email": "support@facedinterview.com",
                }
 
                # Use individual email content for this candidate if provided, otherwise use the template
                email_content_to_use = candidate_email_content if candidate_email_content != email_content_template else email_content_template
                
                # Replace the custom token placeholder with the actual token
                email_content_with_token = email_content_to_use.replace('[TOKEN_PLACEHOLDER]', token)
                
                # Also replace any Django template token placeholders with the actual token
                email_content_with_token = email_content_with_token.replace('{{token}}', token)
                email_content_with_token = email_content_with_token.replace('{{ token }}', token)
                
                print(f"DEBUG send_invite_email: Final token being used for {name}: {token}")
                print(f"DEBUG send_invite_email: Email content contains token: {'token' in email_content_with_token}")
                
                try:
                    template = Template(email_content_with_token)
                    rendered_email = template.render(Context(context))
                except Exception as template_error:
                    print(f"ERROR in template rendering for {name}: {template_error}")
                    print(f"Email content: {email_content_with_token[:200]}...")
                    print(f"Context: {context}")
                    return JsonResponse({"success": False, "error": f"Template rendering error for {name}: {str(template_error)}"}, status=500)
 
                plain_text_email = f"""
Hi {name},
 
{assessment_name} has invited you to take an assessment. The details are below:
 
- Assessment Name: {assessment_name}
- Number of Questions: {time_limit_minutes}
- Start Date: {start_time.strftime('%d %b at %I:%M %p')}
- End Date: {end_time.strftime('%d %b at %I:%M %p (IST)')}
- Time limit: {time_limit_minutes} minutes
 
To start your assessment, please click on the following link:
http://localhost:8000/start-assessment/?token={token}
 
If the link doesn't work, copy and paste it into your browser.
 
General Instructions:
- Please have a valid ID proof ready for verification.
- Make sure that you have a stable internet connection. We recommend using Chrome or Firefox browser.
- Please close all programs that upload or download files in the background (eg. Dropbox, Google Drive, torrent etc).
- To avoid any distractions, you should close all chat windows, screen-saver etc. before starting the test.
- If you encounter any issues during the test or have questions about your experience, please contact the FaceDInterview support team at support@facedinterview.com.
 
Good Luck!
 
For any help, please send email to support@facedinterview.com
Powered by FaceDInterview
"""
 
                # Send HTML email with explicit headers to ensure proper rendering
                try:
                    send_mail(
                        subject=f"Invitation to take the {assessment_name} assessment",
                        message=plain_text_email,  # Plain text fallback
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[email],
                        html_message=rendered_email,  # HTML version
                        fail_silently=False,
                    )
                except Exception as email_error:
                    return JsonResponse({"success": False, "error": f"Failed to send email to {email}: {str(email_error)}"}, status=500)
 
            return JsonResponse({"success": True})
 
        except Assessment.DoesNotExist:
            return JsonResponse({"success": False, "error": f"Assessment '{assessment_name}' not found."}, status=404)
        except Exception as e:
            print(f"ERROR in send_invite_email: {e}")
            return JsonResponse({"success": False, "error": str(e)}, status=500)
 
    return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)

@never_cache
def main_page(request):
    return render(request, 'MainPage.html')
#/////////////////////////////////////////////////////////////////////////////////
def text_dropdown_form(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process as needed
        return redirect('assessment_questions')

    return render(request, 'classification_question/text_dropdown_form.html', {
        'employer': employer
    })

def text_entry_form(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process as needed
        return redirect('assessment_questions')

    return render(request, 'classification_question/text_entry_form.html', {
        'employer': employer
    })

def true_false_form(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process as needed
        return redirect('assessment_questions')

    return render(request, 'classification_question/true_false_form.html', {
        'employer': employer
    })


def resequence_form(request):
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')

    return render(request, 'classification_question/resequence_form.html', {
        'employer': employer
    })



def  multiple_response_form(request):
    if not request.session.get('user_email'):
        return redirect('login')
    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')
    return render(request, 'classification_question/multiple_response_form.html')

def multiselectionmainpage(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    return render(request, 'classification_question/multiselectionmainpage.html', {"employer": employer})


def multiple_choice(request):
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')

    return render(request, 'classification_question/multiple_choice.html', {
        'employer': employer
    })

def essay_type_form(request):
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')

    return render(request, 'classification_question/essay_type_form.html', {
        'employer': employer
    })

def interviewer_review_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')
    return render(request, 'interviewer_review_page.html')

def audio_main_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')
    return render(request, 'classification_question/audio_main_page.html', {"employer": employer})

def classification_main_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')
    return render(request, 'classification_question/classification_main_page.html', {"employer": employer})
def typing(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')
    
    return render(request, 'classification_question/typing.html', {
        'employer': employer
    })

def video_main_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    return render(request, 'classification_question/video_main_page.html', {
        'employer': employer
    })


def sentence_correction_form(request):
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')

    return render(request, 'classification_question/sentence_correction_form.html', {
        'employer': employer
    })
def sentence_response(request):
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')

    return render(request, 'classification_question/sentence_response.html', {
        'employer': employer
    })


def  assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')
    return render(request, 'assessment_view.html')

def  candidate_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    if request.method == 'POST':
        question_text = request.POST.get('questionText')
        answer_text = request.POST.get('answerText')
        # Process the question and answer as needed
        return redirect('assessment_questions')
    return render(request, 'candidate_view.html')

#//////////////////////////////////////////////////////////////////////////////////////////////////

@api_view(["GET"])

@api_view(["GET"])
def get_assessments(request):
    data = [
        {
            "id": "javaFullStack",
            "title": "Java Full stack",
            "description": "Covers full Java stack including Spring Boot & React.",
            "cardIconText": "FD",
            "cardIconBgColor": "#305598",
            "domain": "Tech",
            "imageUrl": "https://placehold.co/280x120/A52A2A/FFFFFF?text=Java+FS",
            "techTagsOverlay": ["JavaScript", "Oops", "Spring"],
            "isPremium": False,
            "createdDate": "2024-03-15",
            "viewLink": "java_advanced_assessment.html",
            "customizeLink": "java_advanced_assessment.html",
            "assessmentType": "Coding",
            "difficulty": "Intermediate",
            "ownedBy": "My Organization",
            "filterTags": ["JavaScript", "General", "Tech", "Java"],
            "humanLanguage": "English"
        },
    ]
    return Response(data)

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .models import Assessment, Question

@csrf_exempt
def save_assessment(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        assessment_name = data.get('name')
        questions = data.get('questions', [])


        # Get the logged-in employer
        user_email = request.session.get('user_email')
        employer = None
        if user_email:
            try:
                from employer_app.models import Employer
                employer = Employer.objects.get(email=user_email)
            except Employer.DoesNotExist:
                pass

        # Always create a new assessment. Wrap in try/except because the DB
        # may still have a unique constraint during transition.
        try:
            assessment = Assessment.objects.create(
                name=assessment_name,
                language='python',  # Default language
                level='intermediate',  # Default level
                type='automatic',  # Set type to automatic for saved assessments
                employer=employer  # Associate with the logged-in employer
            )
        except Exception as e:
            # If a unique constraint or other DB error happens, fall back
            # to get_or_create to avoid 500. We'll append a timestamp suffix
            # to the name when it's already present.
            from django.db import IntegrityError
            if isinstance(e, IntegrityError):
                # Try with a suffixed name to ensure uniqueness
                import time
                suffixed_name = f"{assessment_name} - {int(time.time())}"
                assessment = Assessment.objects.create(
                    name=suffixed_name,
                    language='python',
                    level='intermediate',
                    type='automatic',  # Set type to automatic for saved assessments
                    employer=employer  # Associate with the logged-in employer
                )
            else:
                raise

        # No need to clear old questions, as this is a new assessment

        for q in questions:
            # Map question_type to fit the Question model's constraints
            question_type_mapping = {
                'Multiple Choice': 'MCQ',
                'Multiple Selection': 'MSQ',
                'Text Entry': 'Text',
                'Text Drop Down': 'Text Drop Down',
                'Coding': 'Code',
                'File Upload': 'Upload',
            }
            raw_question_type = q.get('questionType', 'MCQ')
            mapped_question_type = question_type_mapping.get(raw_question_type, 'MCQ')
            
            # Map domain to fit the Question model's constraints
            domain_mapping = {
                'JavaScript': 'TECH',
                'Python': 'TECH',
                'SQL': 'TECH',
                'SAP SD': 'TECH',
                'Test Design Strategy': 'TECH',
                'Quality Terminology': 'TECH',
                'Test Design Techniques': 'TECH',
                'Agile Testing': 'TECH',
                'Risk Management': 'TECH',
                'Test Management': 'TECH',
                'Usability Testing': 'TECH',
                'Test Estimation': 'TECH',
                'Defect Management': 'TECH',
                'Test Levels': 'TECH',
                'Cross-Browser Testing': 'TECH',
                'Localization Testing': 'TECH',
                'Test Metrics': 'TECH',
                'Test Types': 'TECH',
                'Risk-Based Testing': 'TECH',
                'Testing Principles': 'TECH',
            }
            raw_domain = q.get('domain', 'TECH')
            mapped_domain = domain_mapping.get(raw_domain, 'TECH')
            
            # Map depth_of_knowledge to fit the Question model's constraints
            depth_mapping = {
                'Recall & Reproduction': 'Recall',
                'Conceptual Understanding': 'Skill',
                'Skill/Concept': 'Skill',
                'Application': 'Skill',
                'Analysis': 'Strategic',
                'Strategic Thinking': 'Strategic',
                'Extended Thinking': 'Extended',
            }
            raw_depth = q.get('depthOfKnowledge', 'Skill')
            mapped_depth = depth_mapping.get(raw_depth, 'Skill')
            
            # Get question text with fallback
            question_text = q.get('questionTextFull', '').strip()
            if not question_text:
                question_text = q.get('questionText', '').strip()
            if not question_text:
                question_text = q.get('description', '').strip()  # Add description field as fallback
            if not question_text:
                question_text = q.get('text', '').strip()  # Add text field as fallback
            if not question_text:
                question_text = f"Question {len(assessment.questions.all()) + 1} - Please provide question text"
            
            # Debug: Log the question data being processed
            print(f"DEBUG: Processing question data: {q}")
            print(f"DEBUG: questionTextFull: '{q.get('questionTextFull', '')}'")
            print(f"DEBUG: questionText: '{q.get('questionText', '')}'")
            print(f"DEBUG: description: '{q.get('description', '')}'")
            print(f"DEBUG: text: '{q.get('text', '')}'")
            print(f"DEBUG: Final question_text: '{question_text}'")
            
            # Parse the provided time string (supports "MM-SS", "MM:SS", or just "MM")
            time_str = q.get('time', '') or ''
            try:
                if ':' in time_str:
                    parts = time_str.split(':')
                elif '-' in time_str:
                    parts = time_str.split('-')
                elif time_str.strip().isdigit():
                    parts = [time_str.strip()]
                else:
                    parts = []

                minutes = int(parts[0]) if len(parts) >= 1 and str(parts[0]).strip().isdigit() else 5
                seconds = int(parts[1]) if len(parts) >= 2 and str(parts[1]).strip().isdigit() else 0
                time_limit_td = timedelta(minutes=minutes, seconds=seconds)
            except Exception:
                # Fallback to 5 minutes on any parse error
                time_limit_td = timedelta(minutes=5)

            question = Question.objects.create(
                assessment=assessment,
                question_text=question_text,
                topic=q.get('topic', ''),
                question_type=mapped_question_type,
                difficulty=q.get('difficulty', 'Intermediate'),
                depth_of_knowledge=mapped_depth,
                domain=mapped_domain,
                time_limit=time_limit_td,
                points=int(q.get('points', 2)),
            )
            
            # Handle Classification questions with images
            if raw_question_type == 'Classification' and q.get('dropValuesWithImages'):
                # For classification questions, save the image data in the options
                dropValuesWithImages = q.get('dropValuesWithImages', [])
                classNames = q.get('classNames', [])
                correctAnswers = q.get('correctAnswers', {})
                
                # Create a special data structure to preserve all classification data
                classification_data = {
                    'dropValuesWithImages': dropValuesWithImages,
                    'classNames': classNames,
                    'correctAnswers': correctAnswers,
                    'dropValues': q.get('dropValues', [])
                }
                
                # Save as a single option with JSON data
                Option.objects.create(
                    question=question,
                    text=json.dumps(classification_data),
                    is_correct=True  # Mark as correct to identify this as the data option
                )
            else:
                # Handle regular questions with normal options
                for idx, opt_text in enumerate(q.get('options', [])):
                    Option.objects.create(
                        question=question,
                        text=opt_text,
                        is_correct=idx in q.get('correctAnswers', [])
                    )

        # Sync total_time in DB to reflect summed time in UI
        _recompute_and_save_total_time(assessment)
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)
        
def assessment_detail(request, pk):
    assessment = get_object_or_404(Assessment, pk=pk)
    questions = assessment.questions.all()
    return render(request, "assessment_detail.html", {"assessment": assessment, "questions": questions})

@never_cache
def manual_candidate_preview(request, pk):
    assessment = get_object_or_404(Assessment, pk=pk)
    
    # Check if this is a manual assessment with Question objects
    questions = list(assessment.questions.all())
    
    if questions:
        # Manual assessment - use Question objects
        # Prepare questions with options and correct answers for template compatibility
        prepared_questions = []
        for q in questions:
            # Get options for this question and convert to plain text for templates
            options = list(q.options.all())
            option_texts = [opt.text for opt in options]
            # Get correct answer indices
            correct_answers = [i for i, opt in enumerate(options) if opt.is_correct]

            # Create a question object with the expected attributes
            question_data = {
                'id': q.id,
                'question_id': q.id,
                'question_text_full': q.question_text,
                'question_type': q.question_type,
                'topic': q.topic,
                'difficulty': q.difficulty,
                'depth_of_knowledge': q.depth_of_knowledge,
                'domain': q.domain,
                'points': str(q.points),
                'time': str(q.time_limit.total_seconds() // 60) if q.time_limit else '5',
                'options': option_texts,
                'correct_answers': correct_answers,
            }
            prepared_questions.append(question_data)
        
        total_seconds = sum(q.time_limit.total_seconds() if q.time_limit else 0 for q in questions)
        
        return render(request, "manual_candidate_preview.html", {
            "assessment": assessment,
            "questions": prepared_questions,
            "total_seconds": total_seconds,
        })
    else:
        # Automatic assessment - get questions from specific models based on language
        language = assessment.language
        level = assessment.level
        
        # Map language to model
        model_map = {
            "cybersecurity": CybersecurityQuestion,
            "cybersecurity-adv": CybersecurityQuestion_Adv,
            "devops": AdvancedDevOpsQuestion,
            "javascript": JavaScriptQuestion,
            "testing": TestingQuestion,
            "sql": SQLQuestion,
            "python": PythonQuestion,
            "sap": SAPSDQuestion,
        }
        
        # Map level to difficulty
        level_map = {
            "fresher": "Beginner",
            "intermediate": "Intermediate", 
            "experience": "Advanced",
        }
        
        # Handle case where language might be None
        language_lower = safe_lower(language)
        model = model_map.get(language_lower)
        mapped_level = level_map.get(level, "")
        
        if model and mapped_level:
            # Get questions from the specific model
            questions = list(model.objects.filter(difficulty__iexact=mapped_level))
            
            # Ensure all questions have options as lists
            prepared_questions = []
            for q in questions:
                
                # Ensure options is a list
                if hasattr(q, 'options'):
                    if isinstance(q.options, list):
                        options = q.options
                    else:
                        # Convert to list if it's not already
                        options = list(q.options) if hasattr(q.options, '__iter__') else []
                else:
                    options = []
                
                # Ensure correct_answers is a list
                if hasattr(q, 'correct_answers'):
                    if isinstance(q.correct_answers, list):
                        correct_answers = q.correct_answers
                    else:
                        # Convert to list if it's not already
                        correct_answers = list(q.correct_answers) if hasattr(q.correct_answers, '__iter__') else []
                else:
                    correct_answers = []
                
                # Get question text with fallback
                question_text = q.question_text_full
                if not question_text:
                    question_text = getattr(q, 'question_text', '')
                if not question_text:
                    question_text = getattr(q, 'text', '')
                if not question_text:
                    question_text = f"Question {len(assessment.questions.all()) + 1} - Please provide question text"

                # Create the question
                question = Question.objects.create(
                    assessment=assessment,
                    question_text=question_text,
                    topic=q.topic,
                    question_type=mapped_question_type,
                    difficulty=q.difficulty,
                    depth_of_knowledge=mapped_depth,
                    domain=mapped_domain,
                    time_limit=time_limit,
                    points=int(q.points) if q.points.isdigit() else 2,
                )
                
                # Create options for the question
                if q.options:
                    for idx, option_text in enumerate(q.options):
                        is_correct = idx in q.correct_answers if q.correct_answers else False
                        Option.objects.create(
                            question=question,
                            text=option_text,
                            is_correct=is_correct
                        )

                    # After rebuilding question set, recompute total_time
                    _recompute_and_save_total_time(assessment)
            
            # Calculate total time
            total_seconds = 0
            for q in questions:
                try:
                    total_seconds += int(float(q.time)) * 60
                except (ValueError, TypeError):
                    total_seconds += 60 # Default time if not specified

            # Keep DB total_time aligned with displayed total
            _recompute_and_save_total_time(assessment)
            return render(request, "manual_candidate_preview.html", {
                "assessment": assessment,
                "questions": prepared_questions,
                "total_seconds": total_seconds,
            })
        else:
            return HttpResponse("No questions found for this assessment. Please check the language and level settings.", status=400)

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse


from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.core.mail import EmailMessage
import io
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
import json

@csrf_exempt
def send_review_invite(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        reviewers = data.get('reviewers', [])
        questions = data.get('questions', [])
        assessment_title = data.get('assessmentTitle', 'Assessment')

        # Prepare the PDF content (same for all)
        def generate_pdf():
            buffer = io.BytesIO()
            p = canvas.Canvas(buffer)
            width, height = p._pagesize

            left_margin = 40
            right_margin = 40
            usable_width = width - left_margin - right_margin

            # Centered Assessment Title (bold, larger)
            p.setFont("Helvetica-Bold", 22)
            title_text = f"Assessment: {assessment_title}"
            p.drawCentredString(width / 2, height - 60, title_text)

            y = height - 110  # Start below the title

            for idx, q in enumerate(questions, 1):
                # --- Question ---
                text = q.get('questionTextFull') or q.get('questionText') or q.get('description') or ''
                question_str = f"Q{idx}: {text}"
                p.setFont("Helvetica-Bold", 14)
                question_lines = simpleSplit(question_str, "Helvetica-Bold", 14, usable_width)
                for line in question_lines:
                    p.drawString(left_margin, y, line)
                    y -= 22
                    if y < 50:
                        p.showPage()
                        y = height - 50

                # --- Options ---
                options = q.get('options', [])
                correct_answers = q.get('correctAnswers', [])
               
                              
                if options:
                    for opt_idx, opt in enumerate(options, 1):
                        opt_text = opt.get('text', str(opt)) if isinstance(opt, dict) else str(opt)
                        is_correct = False
                        try:
                            if isinstance(correct_answers, list):
                                is_correct = opt_idx-1 in [int(a) for a in correct_answers]
                            else:
                                is_correct = (opt_idx-1 == int(correct_answers))
                        except Exception:
                            pass

                        p.setFont("Helvetica", 12)
                        option_prefix = f"{chr(96+opt_idx)}) "
                        option_lines = simpleSplit(option_prefix + opt_text, "Helvetica", 12, usable_width-20)
                        for i, line in enumerate(option_lines):
                            if is_correct:
                                rect_width = p.stringWidth(line, "Helvetica", 12) + 6
                                p.setFillColorRGB(1, 1, 0)
                                p.rect(left_margin+18, y-2, rect_width, 16, fill=1, stroke=0)
                                p.setFillColorRGB(0, 0, 0)
                            p.drawString(left_margin+20, y, line)
                            y -= 18
                            if y < 50:
                                p.showPage()
                                y = height - 50
                y -= 10
                if y < 50:
                    p.showPage()
                    y = height - 50
            p.save()
            buffer.seek(0)
            return buffer.getvalue()

        pdf_bytes = generate_pdf()

        for reviewer in reviewers:
            email = reviewer['email']
            password = reviewer.get('password', '').strip()
            # If password is set, create a password-protected PDF
            if password:
                # Encrypt PDF with password
                pdf_reader = PdfReader(io.BytesIO(pdf_bytes))
                pdf_writer = PdfWriter()
                for page in pdf_reader.pages:
                    pdf_writer.add_page(page)
                pdf_writer.encrypt(password)
                protected_buffer = io.BytesIO()
                pdf_writer.write(protected_buffer)
                protected_buffer.seek(0)
                pdf_to_send = protected_buffer.getvalue()
            else:
                # No password, send normal PDF
                pdf_to_send = pdf_bytes

            msg = EmailMessage(
                subject=f"Review Invitation: {assessment_title}",
                body="Please find attached the questions for review.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[email]
            )
            msg.attach('questions.pdf', pdf_to_send, 'application/pdf')
            msg.send()

        return JsonResponse({'status': 'success'})
    else:
        return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)


def invite_options_view(request):
    """
    Renders the 'Invite Options' page.
    It uses the assessment name from the session to build the correct invite URLs.
    """
    # Get the assessment name that was saved when the assessment was created
    assessment_name = request.session.get('assessment_name')

    if not assessment_name:
        # Redirect the user if they haven't created an assessment yet
        messages.error(request, "Please create or select an assessment first.")
        return redirect('dashboard') # Or wherever your assessment list is

    context = {
        'assessment_name': assessment_name,
    }
    return render(request, 'invite_options.html', context)



def thank_you_view(request):
    token = request.GET.get('token')
    message = request.GET.get('message', 'Your assessment has been submitted successfully.')

    # If assessment ended due to violations, mark invite as submitted to prevent re-entry
    if token and message:
        lower_msg = message.lower()
        if 'violation' in lower_msg or 'terminated' in lower_msg or 'closed' in lower_msg:
            try:
                invite = CandidateInvite.objects.get(token=token)
                if not invite.submitted:
                    invite.submitted = True
                    invite.save(update_fields=['submitted'])
            except CandidateInvite.DoesNotExist:
                pass

    response = render(request, "automatic_pages/thank_you.html", {
        "token": token,
        "message": message
    })
    
    # Enhanced security headers for terminated assessments
    response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0, private'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    response['X-Frame-Options'] = 'SAMEORIGIN'
    response['X-Content-Type-Options'] = 'nosniff'
    response['X-XSS-Protection'] = '1; mode=block'
    response['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    response['Clear-Site-Data'] = '"cache", "cookies", "storage"'
    
    return response

@csrf_exempt
def terminate_assessment(request):
    """
    Minimal endpoint to terminate an assessment due to violations.
    Marks the invite as submitted so the candidate cannot re-open or navigate back.
    Returns JSON to keep it API-friendly and side-effect free with existing flows.
    """
    if request.method != "POST":
        return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)
    # Accept token from JSON body, form, or query string
    token = None
    try:
        if request.body:
            payload = json.loads(request.body)
            token = payload.get("token")
    except Exception:
        pass
    if not token:
        token = request.POST.get("token") or request.GET.get("token")
    if not token:
        return JsonResponse({"success": False, "error": "Missing token"}, status=400)

    try:
        invite = CandidateInvite.objects.get(token=token)
    except CandidateInvite.DoesNotExist:
        return JsonResponse({"success": False, "error": "Invalid token"}, status=404)

    if not invite.submitted:
        invite.submitted = True
        invite.save(update_fields=["submitted"])
        
        # Log the termination for security audit
        print(f"SECURITY: Assessment terminated for token {token} at {timezone.now()}")

    return JsonResponse({"success": True})

@csrf_exempt
def get_previous_candidates(request):
    """
    Retrieve previously invited candidates for an assessment with date filtering
    """
    if request.method != "GET":
        return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)
    
    # Get assessment name from query parameters
    assessment_name = request.GET.get('assessment_name')
    if not assessment_name:
        return JsonResponse({"success": False, "error": "Assessment name is required"}, status=400)
    
    # Get date range parameters (optional)
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    
    try:
        # Get all assessments with the same name (handle duplicates)
        assessments = Assessment.objects.filter(name=assessment_name)
        if not assessments.exists():
            return JsonResponse({"success": False, "error": "Assessment not found"}, status=404)
        
        # Get employer from session
        user_email = request.session.get('user_email')
        if not user_email:
            return JsonResponse({"success": False, "error": "Not authenticated"}, status=401)
        
        employer = get_object_or_404(Employer, email=user_email)
        
        # Query previously invited candidates for any assessment with this name
        candidates_query = CandidateInvite.objects.filter(
            assessment__in=assessments,
            employer=employer
        ).select_related('assessment').order_by('-created_at')
        
        # Debug logging
        print(f"DEBUG get_previous_candidates: Found {assessments.count()} assessments with name '{assessment_name}'")
        print(f"DEBUG get_previous_candidates: Assessment IDs: {[a.id for a in assessments]}")
        print(f"DEBUG get_previous_candidates: Found {candidates_query.count()} total candidates for assessment '{assessment_name}' and employer '{employer.email}'")
        print(f"DEBUG get_previous_candidates: Start date: {start_date}, End date: {end_date}")
        
        # Apply date filtering if provided
        if start_date:
            try:
                start_datetime = datetime.strptime(start_date, '%Y-%m-%d')
                # Use __gte with start of day
                candidates_query = candidates_query.filter(created_at__gte=start_datetime)
                print(f"DEBUG get_previous_candidates: After start_date filter: {candidates_query.count()} candidates")
            except ValueError:
                return JsonResponse({"success": False, "error": "Invalid start_date format. Use YYYY-MM-DD"}, status=400)
        
        if end_date:
            try:
                end_datetime = datetime.strptime(end_date, '%Y-%m-%d')
                # Use __lte with end of day (23:59:59)
                end_datetime = end_datetime.replace(hour=23, minute=59, second=59, microsecond=999999)
                candidates_query = candidates_query.filter(created_at__lte=end_datetime)
                print(f"DEBUG get_previous_candidates: After end_date filter: {candidates_query.count()} candidates")
            except ValueError:
                return JsonResponse({"success": False, "error": "Invalid end_date format. Use YYYY-MM-DD"}, status=400)
        
        # Convert to list of dictionaries
        candidates = []
        for invite in candidates_query:
            candidate_data = {
                'id': invite.id,
                'name': invite.name,
                'email': invite.email,
                'pan_number': invite.pan_number,
                'token': invite.token,
                'submitted': invite.submitted,
                'feedback_submitted': invite.feedback_submitted,
                'created_at': invite.created_at.isoformat(),
                'start_time': invite.start_time.isoformat() if invite.start_time else None,
                'end_time': invite.end_time.isoformat() if invite.end_time else None,
                'time_zone': invite.time_zone or 'UTC',
                'expiry_date': invite.expiry_date.isoformat() if invite.expiry_date else None,
            }
            
            # Get phone number from CandidateDetail if available
            try:
                candidate_detail = CandidateDetail.objects.get(pan_number=invite.pan_number)
                candidate_data['phone'] = candidate_detail.phone or ''
            except CandidateDetail.DoesNotExist:
                candidate_data['phone'] = ''
            
            candidates.append(candidate_data)
        
        return JsonResponse({
            "success": True,
            "candidates": candidates,
            "total_count": len(candidates),
            "assessment_name": assessment_name
        })
        
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)

@csrf_exempt
def submit_feedback(request):
    if request.method == "POST":
        token = request.POST.get("token")
        feedback_text = request.POST.get("feedback", "")
        
        if token:
            try:
                # Get the candidate invite using token
                invite = CandidateInvite.objects.get(token=token)
                
                # Save feedback to CandidateDetail if it exists
                candidate_detail = CandidateDetail.objects.filter(pan_number=invite.pan_number).first()
                if candidate_detail:
                    candidate_detail.feedback = feedback_text
                    candidate_detail.save()
                
                # Mark feedback as submitted
                invite.feedback_submitted = True
                invite.save()
                
                return render(request, "automatic_pages/final_thank_you.html", {
                    "token": token
                })
            except CandidateInvite.DoesNotExist:
                return render(request, "automatic_pages/thank_you.html", {
                    "message": "Invalid assessment session.",
                    "token": token
                })
        else:
            return render(request, "automatic_pages/thank_you.html", {
                "message": "Assessment token not found.",
                "token": None
            })
 
    return render(request, "automatic_pages/final_thank_you.html")

def candidateinformation_view(request):
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    # Get only candidates invited by this employer
    candidates = CandidateInvite.objects.filter(employer=employer)
    
    # Build JSON data for frontend
    candidates_json = json.dumps([
        {
            "id": c.id,
            "name": c.name,
            "email": c.email,
            "phone": getattr(
                CandidateDetail.objects.filter(pan_number=c.pan_number).first(),
                "phone",
                ""
            ),
            "assessment": {"name": c.assessment.name if c.assessment else ""},
            "submitted": c.submitted,
            "interviewDetails": c.submitted,  # replace with actual logic if needed
            "dateCreated": c.created_at.strftime("%Y-%m-%d") if hasattr(c, "created_at") and c.created_at else "",
            "assessments": [c.assessment.name] if c.assessment else []
        }
        for c in candidates
    ], cls=DjangoJSONEncoder)

    return render(request, "automatic_pages/candidateinformation.html", {
        'candidates_json': candidates_json,
        'employer': employer
    })
from django.db.models import Q
def assessment_report_view(request, candidate_id): 
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    # Candidate-related logic
    candidate = get_object_or_404(CandidateInvite, id=candidate_id)
    
    # Get or create CandidateDetail record
    detail, created = CandidateDetail.objects.get_or_create(
        pan_number=candidate.pan_number,
        defaults={
            'name': candidate.name,
            'email': candidate.email,
        }
    )
    answers = CandidateAnswer.objects.filter(candidate_invite=candidate).order_by('question_order')
    
    # Calculate performance metrics
    total_questions = answers.count()
    correct_answers = answers.filter(is_correct=True).count()
    wrong_answers = answers.filter(is_correct=False, candidate_option__isnull=False).exclude(candidate_option="").count()
    not_attempted = answers.filter(Q(candidate_option__isnull=True) | Q(candidate_option="")).count()

    # Calculate percentage
    percentage = (correct_answers / total_questions * 100) if total_questions > 0 else 0

    # Get candidate level with null-safe handling
    level = get_assessment_level_safe(candidate.assessment)
    cutoff_map = {
        "fresher": 50,
        "intermediate": 60,
        "experience": 70,
    }
    # Null-safe level handling
    level_lower = safe_lower(level)
    cutoff = cutoff_map.get(level_lower, 50)
    is_selected = percentage >= cutoff

    # Update interview_status in CandidateDetail
    if detail:
        detail.interview_status = "Selected" if is_selected else "Not Selected"
        detail.save()

    # Check if feedback was submitted
    feedback_submitted = candidate.feedback_submitted
    candidate_feedback = detail.feedback if detail else None

    # Context with employer
    context = {
        "employer": employer,
        "candidate": candidate,
        "detail": detail,
        "total_questions": total_questions,
        "correct_answers": correct_answers,
        "wrong_answers": wrong_answers,
        "not_attempted": not_attempted,
        "percentage": round(percentage, 2),
        "cutoff": cutoff,
        "is_selected": is_selected,
        "feedback_submitted": feedback_submitted,
        "candidate_feedback": candidate_feedback,
    }
    return render(request, "automatic_pages/assessment_report.html", context)
def result_overview_view(request, candidate_id):
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    # Candidate and answer logic
    candidate = get_object_or_404(CandidateInvite, id=candidate_id)
    answers = CandidateAnswer.objects.filter(candidate_invite=candidate).order_by('question_order')
    assessment = candidate.assessment
    
    # Handle case where language might be None
    language = get_assessment_language_safe(assessment)
    model = MODEL_MAP.get(language)
    question_map = {}

    # Fetch all relevant questions
    question_ids = [a.question_id for a in answers]
    
    # For manual assessments, use the generic Question model
    if assessment.type == 'manual':
        questions = Question.objects.filter(id__in=question_ids)
        for q in questions:
            question_map[str(q.id)] = q
    # For automatic assessments, use language-specific models
    elif model:
        questions = model.objects.filter(question_id__in=question_ids)
        for q in questions:
            question_map[q.question_id] = q

    questions_data = []
    for ans in answers:
        q = question_map.get(ans.question_id)
        if not q:
            continue

        candidate_option = ans.candidate_option
        correct_options = ans.correct_options if isinstance(ans.correct_options, list) else []
        
        # Handle different question models
        if assessment.type == 'manual':
            # For manual assessments, get options from the Option model
            question_options = q.options.all().order_by('id')
            options = [opt.text for opt in question_options]
            correct_options = [i for i, opt in enumerate(question_options) if opt.is_correct]
        else:
            # For automatic assessments, use the JSON options field
            options = q.options

        # Handle different option formats
        if isinstance(options, list):
            option_labels = ['A', 'B', 'C', 'D']
            options_dict = {label: options[i] if i < len(options) else "" for i, label in enumerate(option_labels)}
        elif isinstance(options, dict):
            options_dict = options
        else:
            options_dict = {}

        # Process candidate answer
        candidate_answer_label = ""
        candidate_answer_text = ""
        if candidate_option and candidate_option.strip():  # Check if answer was attempted
            if isinstance(options, list):
                try:
                    idx = int(candidate_option)
                    if 0 <= idx < len(options):
                        candidate_answer_label = ['A', 'B', 'C', 'D'][idx]
                        candidate_answer_text = options[idx]
                    else:
                        candidate_answer_label = "Invalid"
                        candidate_answer_text = "Invalid option selected"
                except (ValueError, IndexError):
                    candidate_answer_label = "Invalid"
                    candidate_answer_text = "Invalid option selected"
            elif isinstance(options, dict):
                candidate_answer_label = candidate_option
                candidate_answer_text = options.get(candidate_option, "Option not found")
        else:
            candidate_answer_label = "Not Attempted"
            candidate_answer_text = "Question was not answered"

        # Process correct answers
        correct_labels = []
        correct_texts = []
        if isinstance(options, list):
            for idx in correct_options:
                try:
                    idx_int = int(idx)
                    if 0 <= idx_int < len(options):
                        correct_labels.append(['A', 'B', 'C', 'D'][idx_int])
                        correct_texts.append(options[idx_int])
                except (ValueError, IndexError):
                    pass
        elif isinstance(options, dict):
            for key in correct_options:
                correct_labels.append(key)
                correct_texts.append(options.get(key, ""))

        # Determine result status
        if not candidate_option or not candidate_option.strip():
            result = "Not Attempted"
        else:
            result = "Correct" if ans.is_correct else "Wrong"

        questions_data.append({
            "question_text_full": q.question_text if assessment.type == 'manual' else q.question_text_full,
            "options": options_dict,
            "candidateAnswer": f"{candidate_answer_label}: {candidate_answer_text}",
            "correctAnswer": ", ".join([f"{l}: {t}" for l, t in zip(correct_labels, correct_texts)]) if correct_texts else "No correct answer specified",
            "result": result,
        })

    return render(request, "automatic_pages/result_overview.html", {
        "employer": employer,
        "candidate": candidate,
        "questions": questions_data,
    })

def assignment_summary(request):
    assignment = request.session.get('automaticAssignment')
    return render(request, "automatic_pages/assignment_summary.html", {'assignment': assignment})




def candidate_login_redirect(request, invite_code):
    # Always render the candidate login page, do not check for employer session
    return render(request, 'candidate_pages/login.html', {'invite_code': invite_code})


# ==========================
# VIDEO STREAM DETECTION SYSTEM
# ==========================

# Load YOLO model
try:
    yolo_model = None
    yolo_path = os.path.join(settings.BASE_DIR, 'yolov5su.pt')
    if os.path.exists(yolo_path):
        from ultralytics import YOLO
        yolo_model = YOLO(yolo_path)
        print("YOLO model loaded successfully")
    else:
        print(f"YOLO model file not found at: {yolo_path}")
except Exception as e:
    print(f"YOLO load error: {e}")
    yolo_model = None

DETECT_CLASSES = [
    'person', 'cell phone', 'laptop', 'mouse', 'remote', 'tablet',
]

@csrf_exempt
def video_stream(request):
    """Handle video frame processing for proxy detection"""
    if request.method == 'POST' and 'image' in request.FILES:
        try:
            image_file = request.FILES['image']
            frame_data = np.frombuffer(image_file.read(), np.uint8)
            frame = cv2.imdecode(frame_data, cv2.IMREAD_COLOR)
            
            if frame is None:
                return JsonResponse({'status': 'error', 'alert': 'Image decoding failed'}, status=400)

            person_count = 0
            detected_objects = []
            alerts = []

            # Process frame with YOLO model
            if yolo_model:
                results = yolo_model.predict(frame, conf=0.5, imgsz=640, verbose=False)
                for r in results:
                    for box in r.boxes:
                        cls_id = int(box.cls[0])
                        cls_name = yolo_model.names[cls_id]
                        if cls_name == 'person':
                            person_count += 1
                        elif cls_name in DETECT_CLASSES:
                            detected_objects.append(cls_name)
            else:
                alerts.append("YOLO model not loaded.")

            # Remove duplicates from detected objects
            unique_objects = list(set(detected_objects))
            
            # Generate alerts based on detection results
            if person_count == 0:
                alerts.append("No person detected.")
            elif person_count == 1:
                alerts.append("One person detected.")
            else:
                alerts.append(f"Multiple persons detected: {person_count}.")

            if unique_objects:
                alerts.append("Objects detected: " + ', '.join(unique_objects))
            else:
                alerts.append("No other objects detected.")

            # Save detection log to database
            try:
                # Try to get candidate invite from session or token
                candidate_invite = None
                session_id = request.session.session_key
                
                # Get client information
                ip_address = get_client_ip(request)
                user_agent = request.META.get('HTTP_USER_AGENT', '')
                
                # Create detection log entry
                DetectionLog.objects.create(
                    candidate_invite=candidate_invite,
                    person_count=person_count,
                    detected_objects=unique_objects,
                    session_id=session_id,
                    ip_address=ip_address,
                    user_agent=user_agent
                )
            except Exception as e:
                print(f"Error saving detection log: {e}")

            return JsonResponse({
                "status": "success",
                "persons": person_count,
                "gadgets": unique_objects,
                "alert": " | ".join(alerts)
            })
            
        except Exception as e:
            print(f"Processing error: {e}")
            return JsonResponse({'status': 'error', 'alert': 'Backend error occurred.'}, status=500)

    return JsonResponse({'status': 'error', 'alert': 'Invalid request.'}, status=400)


def get_log(request):
    """Get detection logs from database"""
    try:
        # Get recent logs (last 100 entries)
        logs = DetectionLog.objects.all()[:100]
        
        log_entries = []
        for log in logs:
            log_entries.append({
                'timestamp': log.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                'persons': str(log.person_count),
                'gadgets': ', '.join(log.detected_objects) if log.detected_objects else 'None'
            })
        
        return JsonResponse({'logs': log_entries})
    except Exception as e:
        print(f"Error fetching logs: {e}")
        return JsonResponse({'logs': []})


def download_log(request):
    """Download detection logs as CSV file"""
    try:
        from django.http import HttpResponse
        import csv
        
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="detection_log.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Timestamp', 'Person Count', 'Detected Objects', 'Session ID', 'IP Address'])
        
        logs = DetectionLog.objects.all().order_by('-timestamp')
        for log in logs:
            writer.writerow([
                log.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                log.person_count,
                ', '.join(log.detected_objects) if log.detected_objects else 'None',
                log.session_id or 'N/A',
                log.ip_address or 'N/A'
            ])
        
        return response
    except Exception as e:
        print(f"Error downloading logs: {e}")
        return JsonResponse({'status': 'error', 'alert': 'Error generating log file.'}, status=500)


def get_client_ip(request):
    """Get client IP address from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

# employer_app/views.py
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404

@require_POST
def delete_assessment(request, assessment_id):
    a = get_object_or_404(Assessment, pk=assessment_id)
    a.is_deleted = True
    a.deleted_at = timezone.now()
    a.save(update_fields=['is_deleted', 'deleted_at'])
    return JsonResponse({'status': 'ok'})

@require_POST
def restore_assessment(request, assessment_id):
    a = get_object_or_404(Assessment, pk=assessment_id)
    a.is_deleted = False
    a.deleted_at = None
    a.save(update_fields=['is_deleted', 'deleted_at'])
    return JsonResponse({'status': 'ok'})

#/////////////////////////////////////////////
@csrf_exempt
def verify_id(request):
    if request.method == "POST":
        try:
            import pytz
            import json
            from datetime import datetime, timedelta
            # Parse JSON payload
            data = json.loads(request.body)
            assessment_name = data.get("assessment_name")
            candidate_email = data.get("email")
            candidate_name = data.get("name")
            scheduled_start = data.get("scheduled_start")
            scheduled_end = data.get("scheduled_end")
            tz_str = data.get("timezone") or "Asia/Kolkata"
            tz = pytz.timezone(tz_str)
            def parse_datetime_flexible(dt_str):
                if not dt_str:
                    return None
                try:
                    return tz.localize(datetime.strptime(dt_str, "%Y-%m-%dT%H:%M"))
                except Exception:
                    pass
                try:
                    return tz.localize(datetime.strptime(dt_str, "%b %d, %Y, %I:%M %p"))
                except Exception:
                    pass
                return None
            def format_date_for_display(dt):
                day = dt.day
                month = dt.strftime('%b')
                hours = dt.hour
                minutes = dt.minute
                ampm = 'PM' if hours >= 12 else 'AM'
                formatted_hours = hours % 12 if hours % 12 != 0 else 12
                formatted_minutes = f'{minutes:02d}'
                return f"{day} {month} at {formatted_hours}:{formatted_minutes} {ampm}"
            start_dt = parse_datetime_flexible(scheduled_start)
            end_dt = parse_datetime_flexible(scheduled_end)
            if start_dt and end_dt:
                access_date_from = format_date_for_display(start_dt)
                access_date_till = f"{format_date_for_display(end_dt)} (IST)"
            else:
                return JsonResponse({"success": False, "error": "Assessment must have scheduled start and end times."})
            # Fetch assessment and candidate invite
            from .models import Assessment, CandidateInvite
            # Get the most recent assessment with this name to handle duplicates
            assessment = Assessment.objects.filter(name=assessment_name).order_by('-id').first()
            if not assessment:
                return JsonResponse({"success": False, "error": "Assessment not found."}, status=404)
            invite = CandidateInvite.objects.filter(email=candidate_email, assessment=assessment).first()
            token = invite.token if invite else None
            # Compose email
            subject = f"Assessment Invitation: {assessment_name}"
            link = f"https://www.facedinterview.com/start-assessment/?token={token}" if token else "(No token found)"
            message = (
                f"Dear {candidate_name},\n\n"
                f"You are invited to take the assessment '{assessment_name}'.\n"
                f"Access period: {access_date_from} to {access_date_till}\n"
                f"Assessment link: {link}\n\n"
                f"Best regards,\nThe Team"
            )
            from django.core.mail import send_mail
            send_mail(subject, message, None, [candidate_email], fail_silently=False)
            return JsonResponse({"success": True, "message": "Invitation email sent."})
        except Assessment.DoesNotExist:
            return JsonResponse({"success": False, "error": "Assessment not found."})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})
    return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)
    # 🚫 Cross-validation first
    for other_type, other_pattern in ID_PATTERNS.items():
        if other_type != id_type and re.match(other_pattern, id_number):
            return JsonResponse({
                "status": "error",
                "error_message": f"{other_type.replace('-', ' ').title()} number detected. Please provide only your {id_type.replace('-', ' ').title()}."
            })
 
    # ✅ Now validate selected type
    pattern = ID_PATTERNS[id_type]
    if not re.match(pattern, id_number):
        return JsonResponse({
            "status": "error",
            "error_message": f"Invalid {id_type.replace('-', ' ').title()} format"
        })
 
    return JsonResponse({"status": "valid", "type": id_type})
 
 

# from django.views.decorators.csrf import csrf_exempt
# from django.http import JsonResponse
# from .models import InterviewCandidate

@csrf_exempt
def add_interview_candidate(request):
    if request.method == 'POST':
        try:
            # Get form data
            candidate_name = request.POST.get('candidate_name')
            pan_number = request.POST.get('pan_number')
            candidate_email = request.POST.get('candidate_email')
            phone_number = request.POST.get('phone_number', '')
            interview_type = request.POST.get('interview_type')
            feedback_template = request.POST.get('feedback_template')
            time_zone = request.POST.get('time_zone')
            interview_start_time = request.POST.get('interview_start_time')
            interview_end_time = request.POST.get('interview_end_time')
            
            # Get the current employer
            user_email = request.session.get('user_email')
            if not user_email:
                return JsonResponse({
                    'success': False,
                    'error': 'User not authenticated'
                })
            
            try:
                employer = Employer.objects.get(email=user_email)
            except Employer.DoesNotExist:
                return JsonResponse({
                    'success': False,
                    'error': 'Employer not found'
                })
            
            # Validate required fields
            if not all([candidate_name, pan_number, candidate_email, interview_type, 
                       feedback_template, time_zone, interview_start_time, interview_end_time]):
                return JsonResponse({
                    'success': False,
                    'error': 'All required fields must be filled'
                })
            
            # Parse datetime strings
            try:
                start_time = datetime.strptime(interview_start_time, '%Y-%m-%dT%H:%M')
                end_time = datetime.strptime(interview_end_time, '%Y-%m-%dT%H:%M')
            except ValueError as e:
                return JsonResponse({
                    'success': False,
                    'error': f'Invalid datetime format: {str(e)}'
                })
            
            # Check if candidate already exists
            if InterviewCandidate.objects.filter(pan_number=pan_number).exists():
                return JsonResponse({
                    'success': False,
                    'error': 'Candidate with this PAN number already exists'
                })
            
            # Generate unique token
            import uuid
            token = str(uuid.uuid4())
            
            # Create the interview candidate with ALL required fields explicitly set
            candidate = InterviewCandidate.objects.create(
                interview_type=interview_type,
                feedback_template=feedback_template,
                time_zone=time_zone,
                candidate_name=candidate_name,
                pan_number=pan_number,
                phone=phone_number,
                email=candidate_email,
                interview_start_time=start_time,
                interview_end_time=end_time,
                token=token,
                status='Pending',
                invited=False,
                session_expired=False,
                feedback_submitted=False,  # Explicitly set this field
                created_by=employer,
                interviewer=employer,
            )
            
            return JsonResponse({
                'success': True,
                'message': 'Candidate added successfully',
                'candidate': {
                    'id': candidate.id,
                    'name': candidate.candidate_name,
                    'email': candidate.email,
                    'pan_number': candidate.pan_number,
                    'phone': candidate.phone,
                    'start_time': candidate.interview_start_time.strftime('%Y-%m-%d %H:%M'),
                    'end_time': candidate.interview_end_time.strftime('%Y-%m-%d %H:%M'),
                    'status': candidate.status,
                    'token': candidate.token
                }
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'An error occurred: {str(e)}'
            })
    
    return JsonResponse({
        'success': False,
        'error': 'Invalid request method'
    })
from django.template import Template, Context
from django.core.mail import EmailMessage
from django.conf import settings

@csrf_exempt
def send_interview_invite(request):
    if request.method == "POST":
        pan_number = request.POST.get('pan_number')
        interview_type = request.POST.get('interview_type')
        feedback_template = request.POST.get('feedback_template')
        time_zone = request.POST.get('time_zone')
        start_interview_time = request.POST.get('start_interview_time')
        
        print(f"DEBUG: Sending live interview invitation for PAN: {pan_number}")
        print(f"DEBUG: Interview details - Type: {interview_type}, Template: {feedback_template}, Timezone: {time_zone}")
        
        try:
            candidate = InterviewCandidate.objects.get(pan_number=pan_number)
            print(f"DEBUG: Found live interview candidate: {candidate.candidate_name}")
            
            # Update candidate with new interview details if provided
            if interview_type:
                candidate.interview_type = interview_type
            if feedback_template:
                candidate.feedback_template = feedback_template
            if time_zone:
                candidate.time_zone = time_zone
            if start_interview_time:
                # Parse and update start time
                try:
                    tz_str = time_zone or 'Asia/Kolkata'
                    if 'Asia/Calcutta' in tz_str:
                        tz_str = 'Asia/Kolkata'
                    tz = pytz.timezone(tz_str)
                    dt = datetime.strptime(start_interview_time, "%Y-%m-%dT%H:%M")
                    candidate.interview_start_time = tz.localize(dt)
                    print(f"DEBUG: Updated start time to: {candidate.interview_start_time}")
                except Exception as e:
                    print(f"DEBUG: Error parsing start time: {e}")
            # Ensure end time exists and is timezone-aware; if absent, keep saved one
            if not candidate.interview_end_time and candidate.interview_start_time:
                # Default to 30 minutes after start if end not provided earlier
                try:
                    candidate.interview_end_time = candidate.interview_start_time + timedelta(minutes=30)
                except Exception:
                    pass
            
            candidate.save()
            print(f"DEBUG: Candidate interview times - Start: {candidate.interview_start_time}, End: {candidate.interview_end_time}")
            # Copy the content from your Liveinterview.html <div id="email-template">
            email_template_html = """
<p>Hi {{candidate_name}},</p>
<p>{{company_name}} has invited you to take an interview. The details are below-</p>
<ul>
    {% comment %} <li>Assessment Name: {{assessment_name}}</li> {% endcomment %}
    <li>Interview type: {{interview_type}}</li>
    <li>Start Date: {{start_time}}</li>
    <li>End Date: {{end_time}}</li>
    <li>Time zone: {{time_zone}}</li>
</ul>
<p>If you are unable to attempt the interview within the due date, you can request an <span style="color: #2563eb; text-decoration: underline; cursor: pointer;">extension</span> before you start the interview.</p>
<p>To get acquainted with the environment, you can refer to <span style="color: #2563eb; text-decoration: underline; cursor: pointer;">Platform Help</span> and also check out <span style="color: #2563eb; text-decoration: underline; cursor: pointer;">System Requirements</span>.</p>
<p style="text-align: center; margin-top: 1.5rem; margin-bottom: 1.5rem;">
    <a href="https://www.facedinterview.com/start-interview/?token={{ token }}" style="background-color: #2563eb; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold;">Start Interview</a>
</p>
<p>General Instructions:</p>
<ul>
    <li>{{id_proof_instruction}}</li>
    <li>Make sure that you have a stable internet connection. We recommend using Chrome or Firefox browser.</li>
    <li>Please close all programs that upload or download files in the background (eg. Dropbox, Google Drive, torrent etc).</li>
    <li>To avoid any distractions, you should close all chat windows, screen-saver etc. before starting the test.</li>
    <li>If you encounter any issues during the test or have questions about your experience, please contact the FaceDInterview support team at <span style="color: #2563eb; text-decoration: underline; cursor: pointer;">{{contact_us_email}}</span>.</li>
    <li>They'll be happy to assist you promptly.</li>
</ul>
<p>Good Luck!</p>
<p style="text-align: right; margin-top: 2rem;">For any help, please send email to <span style="color: #2563eb; text-decoration: underline; cursor: pointer;">{{contact_us_email}}</span></p>
<p style="text-align: right;">Powered by FaceDInterview</p>
"""
            # Format times in the intended local timezone for email display
            try:
                import pytz, re
                tz_display = candidate.time_zone or settings.TIME_ZONE or 'Asia/Kolkata'
                # Extract a valid tz identifier if the display contains extra text
                m = re.search(r'([A-Za-z]+\/[A-Za-z_]+)', tz_display)
                tz_id = m.group(1) if m else tz_display
                if 'Asia/Calcutta' in tz_id:
                    tz_id = 'Asia/Kolkata'
                tz_local = pytz.timezone(tz_id)
            except Exception:
                import pytz
                tz_local = pytz.timezone('Asia/Kolkata')

            start_dt = candidate.interview_start_time
            end_dt = candidate.interview_end_time
            try:
                if hasattr(start_dt, 'astimezone'):
                    start_local = start_dt.astimezone(tz_local)
                else:
                    start_local = start_dt
                if hasattr(end_dt, 'astimezone'):
                    end_local = end_dt.astimezone(tz_local)
                else:
                    end_local = end_dt
            except Exception:
                # Fallback to original values if conversion fails
                start_local = start_dt
                end_local = end_dt

            formatted_start = start_local.strftime("%B %d, %Y at %I:%M %p") if start_local else ""
            formatted_end = end_local.strftime("%B %d, %Y at %I:%M %p") if end_local else ""

            # Prepare context for template rendering
            context = Context({
                "candidate_name": candidate.candidate_name,
                "company_name": "FDI",
                "assessment_name": "",  # Add if needed
                "interview_type": candidate.interview_type,
                "start_time": formatted_start,
                "end_time": formatted_end,
                "time_zone": candidate.time_zone,
                "token": candidate.token,
                "id_proof_instruction": "Please have your PAN card ready for verification",
                "contact_us_email": "support@facedinterview.com",
            })
            # Render the template string with context
            template = Template(email_template_html)
            html_content = template.render(context)
            subject = "Invitation for Interview"
            
            try:
                email = EmailMessage(
                    subject=subject,
                    body=html_content,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[candidate.email],
                )
                email.content_subtype = "html"
                email.send()
                candidate.invited = True
                candidate.save()
                print(f"DEBUG: Successfully sent live interview invitation to {candidate.candidate_name} ({candidate.email})")
                return JsonResponse({'success': True, 'token': candidate.token})
            except Exception as email_error:
                error_msg = str(email_error)
                print(f"DEBUG: Failed to send live interview email to {candidate.email}: {error_msg}")
                return JsonResponse({'success': False, 'error': f'Failed to send email: {error_msg}'})
                
        except InterviewCandidate.DoesNotExist:
            print(f"DEBUG: Live interview candidate with PAN {pan_number} not found")
            return JsonResponse({'success': False, 'error': f'Candidate with PAN {pan_number} not found. Please add the candidate first.'})
        except Exception as e:
            print(f"DEBUG: Error in send_interview_invite: {e}")
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)
from django.shortcuts import render, get_object_or_404

@never_cache
def start_interview(request):
    token = request.GET.get('token')
    if not token:
        return HttpResponse("Missing token", status=400)
    try:
        candidate = InterviewCandidate.objects.get(token=token)
    except InterviewCandidate.DoesNotExist:
        return HttpResponse("Invalid token", status=404)
    # Calculate duration in minutes
    duration_minutes = int((candidate.interview_end_time - candidate.interview_start_time).total_seconds() // 60)
    # Format times in the candidate's timezone for display
    def format_in_timezone(dt, tz_display):
        try:
            import pytz, re
            tz_id_match = re.search(r'([A-Za-z]+\/[A-Za-z_]+)', tz_display or '')
            tz_id = tz_id_match.group(1) if tz_id_match else (tz_display or '')
            if 'Asia/Calcutta' in tz_id:
                tz_id = 'Asia/Kolkata'
            tz = pytz.timezone(tz_id) if tz_id else None
            if tz:
                if getattr(dt, 'tzinfo', None):
                    local_dt = dt.astimezone(tz)
                else:
                    local_dt = tz.localize(dt)
                return local_dt.strftime("%B %d, %Y at %I:%M %p")
        except Exception:
            pass
        # Fallback
        try:
            return dt.strftime("%B %d, %Y at %I:%M %p")
        except Exception:
            return str(dt)
    context = {
        "candidate_name": candidate.candidate_name,
        "interview_type": candidate.interview_type,
        "start_time": format_in_timezone(candidate.interview_start_time, candidate.time_zone),
        "end_time": format_in_timezone(candidate.interview_end_time, candidate.time_zone),
        "time_zone": candidate.time_zone,
        "duration_minutes": duration_minutes,
        "token": candidate.token,
    }
    return render(request, "candidate_prejoin_page.html", context)
# Update the candidate_page view to include feedback data:

@never_cache
def candidate_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    # Show ONLY candidates scheduled by the logged-in employer (creator or interviewer)
    candidates = (
        InterviewCandidate.objects
        .select_related('interviewer')
        .filter(Q(created_by=employer) | Q(interviewer=employer))
    )
    
    # Add feedback data and dynamic status to each candidate
    for candidate in candidates:
        try:
            feedback = InterviewFeedback.objects.filter(interview_candidate=candidate).first()
            candidate.feedback = feedback
        except:
            candidate.feedback = None
        
        # Update status to dynamic status
        dynamic_status = candidate.get_dynamic_status()
        if dynamic_status != candidate.status:
            candidate.status = dynamic_status
            candidate.save()
    
    return render(request, "candidate.html", {
        "employer": employer,
        "candidates": candidates
    })

# Add new view for displaying feedback:

@never_cache
def view_feedback(request, candidate_id):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    # Get the interview candidate and their feedback
    candidate = get_object_or_404(InterviewCandidate, id=candidate_id)
    
    try:
        feedback = InterviewFeedback.objects.get(interview_candidate=candidate)
    except InterviewFeedback.DoesNotExist:
        # If no feedback exists, redirect back with message
        messages.error(request, 'No feedback available for this candidate.')
        return redirect('candidate')
    
    # Prepare ratings data for template
    ratings = [
        {'name': 'Solution approach', 'score': feedback.solution_approach},
        {'name': 'Coding language', 'score': feedback.coding_language},
        {'name': 'Code completeness', 'score': feedback.code_completeness},
        {'name': 'Use case coverage', 'score': feedback.use_case_coverage},
    ]
    
    # Process skills data
    skills = []
    if feedback.skills_assessment:
        for skill_name, skill_data in feedback.skills_assessment.items():
            if isinstance(skill_data, dict):
                score = skill_data.get('score', 0)
                max_score = skill_data.get('max', 5)
            else:
                # Handle legacy format where it might just be a score
                score = skill_data if isinstance(skill_data, int) else 0
                max_score = 5
            
            percentage = (score / max_score * 100) if max_score > 0 else 0
            skills.append({
                'name': skill_name,
                'score': score,
                'max': max_score,
                'percentage': percentage
            })

    # Determine total_time to display: prefer interviewer's recorded total_time if present
    total_time = None
    try:
        if hasattr(candidate, 'feedback') and candidate.feedback and candidate.feedback.total_time:
            total_time = candidate.feedback.total_time
    except Exception:
        total_time = None

    # Fallback to computed duration from start/end times
    if not total_time:
        interview_start = getattr(candidate, 'interview_start_time', None)
        interview_end = getattr(candidate, 'interview_end_time', None)
        total_time = "00:00:00"
        if interview_start and interview_end:
            duration = interview_end - interview_start
            total_seconds = int(duration.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            seconds = total_seconds % 60
            total_time = f"{hours:02}:{minutes:02}:{seconds:02}"

    # Final fallback: if still default, try reading from query (?time=hh:mm:ss)
    if (not total_time) or (total_time == "00:00:00"):
        q_time = request.GET.get('time')
        if q_time and isinstance(q_time, str) and len(q_time.split(':')) == 3:
            total_time = q_time

    context = {
        'candidate': candidate,
        'feedback': feedback,
        'ratings': ratings,
        'skills': skills,
        'overall_rating': feedback.overall_rating,
        'total_time': total_time,  # Pass to template
    }
    
    return render(request, 'View_Feedback.html', context)

@csrf_exempt
def delete_candidates(request):
    """
    Delete selected InterviewCandidate records for the logged-in employer and return JSON.
    Secured to only delete candidates created by or assigned to the employer.
    Expected JSON body: { ids: [1,2,3] }
    """
    if request.method != 'POST':
        return JsonResponse({"success": False, "error": "Invalid method"}, status=405)
    try:
        user_email = request.session.get('user_email')
        if not user_email:
            return JsonResponse({"success": False, "error": "Not authenticated"}, status=401)
        try:
            employer = Employer.objects.get(email=user_email)
        except Employer.DoesNotExist:
            return JsonResponse({"success": False, "error": "Invalid employer"}, status=403)

        payload = json.loads(request.body or '{}')
        ids = payload.get('ids') or []
        if not isinstance(ids, list) or not ids:
            return JsonResponse({"success": False, "error": "No candidate IDs provided"}, status=400)

        qs = InterviewCandidate.objects.filter(id__in=ids).filter(Q(created_by=employer) | Q(interviewer=employer))
        found_ids = list(qs.values_list('id', flat=True))
        deleted_count, _ = qs.delete()

        return JsonResponse({
            "success": True,
            "deleted_ids": found_ids,
            "deleted_count": deleted_count
        })
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)
@never_cache
def live_interview_page_view(request):
    token = request.GET.get('token')
    if not token:
        return HttpResponse("Missing token", status=400)
    try:
        candidate = InterviewCandidate.objects.get(token=token)
    except InterviewCandidate.DoesNotExist:
        return HttpResponse("Invalid token", status=404)
    
    # Check if session is expired
    if candidate.session_expired:
        return render(request, "session_expired.html", {
            "message": "This interview session has expired. Both parties have already connected and the session is no longer available."
        })
    
    # Get interviewer information (use created_by as the interviewer)
    interviewer_name = "Interviewer"
    if candidate.created_by:
        interviewer_name = f"{candidate.created_by.first_name} {candidate.created_by.last_name}".strip()
        if not interviewer_name or interviewer_name == " ":
            interviewer_name = candidate.created_by.email.split('@')[0] if candidate.created_by.email else "Interviewer"
    
    context = {
        "candidate_name": candidate.candidate_name,
        "interviewer_name": interviewer_name,
        "interview_type": candidate.interview_type,
        "token": token,
    }
    
    # Render the interviewer WebSocket-enabled interface under the
    # live-interview route to keep the desired URL while preserving
    # current real-time functionality.
    return render(request, "interviewer_interface.html", context)
@csrf_exempt
def websocket_health_check(request):
    """Health check endpoint for WebSocket routing"""
    return JsonResponse({
        "status": "ok",
        "message": "WebSocket routing is configured",
        "websocket_urls": [
            "/ws/interview/{session_id}/interviewer/",
            "/ws/interview/{session_id}/candidate/"
        ]
    })

@csrf_exempt
def submit_interview_feedback(request):
    """Handle interview feedback submission from both candidates and interviewers"""
    print(f"🔍 submit_interview_feedback called with method: {request.method}")
    
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            token = data.get('token')
            feedback_text = data.get('feedback', '')
            
            # Check if this is interviewer feedback (has additional fields)
            is_interviewer_feedback = any(key in data for key in ['solutionApproach', 'codingLanguage', 'codeCompleteness', 'useCaseCoverage', 'overallRating', 'recommendToHire'])
            
            print(f"🔍 Received data: token={token}, feedback={feedback_text[:50]}..., is_interviewer={is_interviewer_feedback}")
            
            if not token:
                print("❌ No token provided")
                return JsonResponse({
                    'success': False,
                    'error': 'Token is required'
                })
            
            # Find the interview candidate by token
            try:
                candidate = InterviewCandidate.objects.get(token=token)
                print(f"🔍 Found candidate: {candidate.candidate_name}")
                
                if is_interviewer_feedback:
                    # Handle interviewer feedback - save to InterviewFeedback model
                    from django.utils import timezone
                    
                    # Get interviewer ID from the data or session
                    interviewer_id = data.get('interviewer_id')
                    if not interviewer_id:
                        # Try to get from session
                        if request.session.get('user_email'):
                            try:
                                employer = Employer.objects.get(email=request.session.get('user_email'))
                                interviewer_id = employer.id
                                print(f"🔍 Got interviewer ID from session: {interviewer_id}")
                            except Employer.DoesNotExist:
                                print("❌ No interviewer found in session")
                                return JsonResponse({
                                    'success': False,
                                    'error': 'Interviewer not found'
                                })
                        else:
                            print("❌ No interviewer ID provided and no session")
                            return JsonResponse({
                                'success': False,
                                'error': 'Interviewer ID is required'
                            })
                    
                    # Get or create InterviewFeedback
                    feedback, created = InterviewFeedback.objects.get_or_create(
                        interview_candidate=candidate,
                        interviewer_id=interviewer_id,
                        defaults={
                            'solution_approach': data.get('solutionApproach', 0),
                            'coding_language': data.get('codingLanguage', 0),
                            'code_completeness': data.get('codeCompleteness', 0),
                            'use_case_coverage': data.get('useCaseCoverage', 0),
                            'overall_rating': data.get('overallRating', 0),
                            'total_time': data.get('totalTime') or data.get('time') or '',
                            'recommend_to_hire': data.get('recommendToHire', 'N/A'),
                            'additional_comments': data.get('additionalComments', ''),
                            'is_draft': data.get('isDraft', False),
                            'submitted_at': timezone.now()
                        }
                    )
                    
                    if not created:
                        # Update existing feedback
                        feedback.solution_approach = data.get('solutionApproach', 0)
                        feedback.coding_language = data.get('codingLanguage', 0)
                        feedback.code_completeness = data.get('codeCompleteness', 0)
                        feedback.use_case_coverage = data.get('useCaseCoverage', 0)
                        feedback.overall_rating = data.get('overallRating', 0)
                        # Always upsert total_time if present (handles early persistence on end)
                        if data.get('totalTime') or data.get('time'):
                            feedback.total_time = data.get('totalTime') or data.get('time')
                        # Upsert session_id if provided
                        if data.get('sessionId'):
                            feedback.session_id = data.get('sessionId')
                        feedback.recommend_to_hire = data.get('recommendToHire', 'N/A')
                        feedback.additional_comments = data.get('additionalComments', '')
                        feedback.is_draft = data.get('isDraft', False)
                        feedback.submitted_at = timezone.now()
                        feedback.save()
                    
                    print(f"✅ Interviewer feedback saved for candidate {candidate.candidate_name}")
                    print(f"📊 Overall Rating: {feedback.overall_rating}/5")
                    
                else:
                    # Handle candidate feedback - save to InterviewCandidate model
                    candidate.candidate_feedback = feedback_text
                    candidate.feedback_submitted = True
                    candidate.save(update_fields=['candidate_feedback', 'feedback_submitted'])
                    
                    print(f"✅ Candidate feedback submitted for {candidate.candidate_name}")
                    print(f"📝 Feedback: {feedback_text[:100]}...")
                
                return JsonResponse({
                    'success': True,
                    'message': 'Feedback submitted successfully'
                })
                
            except InterviewCandidate.DoesNotExist:
                return JsonResponse({
                    'success': False,
                    'error': 'Interview candidate not found'
                })
                
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'error': 'Invalid JSON data'
            })
        except Exception as e:
            print(f"❌ Error submitting interview feedback: {e}")
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return JsonResponse({
        'success': False,
        'error': 'Invalid request method'
    })

@csrf_exempt
def update_interview_status(request):
    """Update interview status when violations occur"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            token = data.get('token')
            status = data.get('status')
            reason = data.get('reason', '')
            
            if not token or not status:
                return JsonResponse({
                    'success': False,
                    'error': 'Token and status are required'
                })
            
            # Find the interview candidate by token
            try:
                candidate = InterviewCandidate.objects.get(token=token)
                candidate.status = status
                candidate.save(update_fields=['status'])
                
                print(f"✅ Interview status updated to '{status}' for candidate {candidate.candidate_name} (Token: {token})")
                if reason:
                    print(f"📝 Reason: {reason}")
                
                return JsonResponse({
                    'success': True,
                    'message': f'Interview status updated to {status}'
                })
                
            except InterviewCandidate.DoesNotExist:
                return JsonResponse({
                    'success': False,
                    'error': 'Interview candidate not found'
                })
                
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'error': 'Invalid JSON data'
            })
        except Exception as e:
            print(f"❌ Error updating interview status: {e}")
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return JsonResponse({
        'success': False,
        'error': 'Invalid request method'
    })

@never_cache
def interview_terminated_view(request):
    """View for when interview is terminated due to proxy violations.

    This page must be accessible to candidates (not authenticated) and interviewers.
    If an authenticated employer is present, include it in context; otherwise render
    the termination details without requiring login.
    """
    from datetime import timedelta

    employer = None
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
        except Employer.DoesNotExist:
            employer = None

    # Get interview details from parameters
    session_id = request.GET.get('session_id') or request.GET.get('token') or 'N/A'
    candidate_name = request.GET.get('candidate_name', '')
    interview_type = request.GET.get('interview_type', '')
    violation_count = request.GET.get('violation_count', '4')
    violation_limit = request.GET.get('violation_limit', '4')
    interview_start_time = request.GET.get('start_time', '')

    # Initialize variables for duration calculation
    interview_end_time = None
    interview_start_dt = None
    interview_duration = "N/A"

    # If not provided in query, try to fetch from DB using session_id
    try:
        if session_id and session_id != 'N/A':
            ic = InterviewCandidate.objects.filter(token=session_id).first()
            if ic:
                if not candidate_name:
                    candidate_name = ic.candidate_name or 'Unknown'
                if not interview_type:
                    interview_type = ic.interview_type or 'Live Interview'
                # Prefer DB times if available
                interview_start_dt = getattr(ic, 'interview_start_time', None)
                interview_end_time = getattr(ic, 'interview_end_time', None)
    except Exception:
        pass

    # If start time is still not found, try to parse from GET param
    from django.utils.dateparse import parse_datetime
    if not interview_start_dt and interview_start_time:
        try:
            interview_start_dt = parse_datetime(interview_start_time)
        except Exception:
            interview_start_dt = None

    # Use current time as termination time if not found
    termination_time = interview_end_time or timezone.now()

    # Calculate duration if possible
    if interview_start_dt and termination_time:
        try:
            duration = termination_time - interview_start_dt
            total_seconds = int(duration.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            if hours > 0:
                interview_duration = f"{hours}h {minutes}m"
            else:
                interview_duration = f"{minutes}m"
        except Exception:
            interview_duration = "N/A"

    # Try to get actual violation logs if session_id is provided
    violations = []
    try:
        if session_id != 'N/A':
            recent_logs = DetectionLog.objects.filter(
                session_id=session_id
            ).order_by('-timestamp')[:10]

            for log in recent_logs:
                violation_type = "Unknown violation"
                if log.person_count == 0:
                    violation_type = "No participant detected for extended period"
                elif log.person_count > 1:
                    violation_type = "Multiple people detected"
                elif log.detected_objects:
                    violation_type = f"Electronic device detected: {', '.join(log.detected_objects)}"

                violations.append({
                    'type': violation_type,
                    'timestamp': log.timestamp,
                })
    except Exception as e:
        print(f"Error fetching violation logs: {e}")

    context = {
        'employer': employer,
        'session_id': session_id,
        'candidate_name': candidate_name,
        'interview_type': interview_type,
        'violation_count': violation_count,
        'violation_limit': violation_limit,
        'violations': violations,
        'interview_start_time': interview_start_dt,
        'termination_time': termination_time,
        'interview_duration': interview_duration,  # <-- Pass to template
    }

    return render(request, 'interview_terminated.html', context)
@never_cache
def candidate_interview_page(request):
    token = request.GET.get('token')
    if not token:
        return HttpResponse("Missing token", status=400)
    try:
        candidate = InterviewCandidate.objects.get(token=token)
    except InterviewCandidate.DoesNotExist:
        return HttpResponse("Invalid token", status=404)
    
    # Check if session is expired
    if candidate.session_expired:
        return render(request, "session_expired.html", {
            "message": "This interview session has expired. Both parties have already connected and the session is no longer available."
        })
    
    duration_minutes = int((candidate.interview_end_time - candidate.interview_start_time).total_seconds() // 60)
    
    # Get interviewer information (use created_by as the interviewer)
    interviewer_name = "Interviewer"
    if candidate.created_by:
        interviewer_name = f"{candidate.created_by.first_name} {candidate.created_by.last_name}".strip()
        if not interviewer_name or interviewer_name == " ":
            interviewer_name = candidate.created_by.email.split('@')[0] if candidate.created_by.email else "Interviewer"
    
    # Format times in the candidate's timezone for display consistency
    def format_in_timezone(dt, tz_display):
        try:
            import pytz, re
            tz_id_match = re.search(r'([A-Za-z]+\/[A-Za-z_]+)', tz_display or '')
            tz_id = tz_id_match.group(1) if tz_id_match else (tz_display or '')
            if 'Asia/Calcutta' in tz_id:
                tz_id = 'Asia/Kolkata'
            tz = pytz.timezone(tz_id) if tz_id else None
            if tz:
                if getattr(dt, 'tzinfo', None):
                    local_dt = dt.astimezone(tz)
                else:
                    local_dt = tz.localize(dt)
                return local_dt.strftime("%d %b, %Y %I:%M %p")
        except Exception:
            pass
        try:
            return dt.strftime("%d %b, %Y %I:%M %p")
        except Exception:
            return str(dt)

    context = {
        "candidate_name": candidate.candidate_name,
        "interviewer_name": interviewer_name,
        "interview_type": candidate.interview_type,
        "start_time": format_in_timezone(candidate.interview_start_time, candidate.time_zone),
        "end_time": format_in_timezone(candidate.interview_end_time, candidate.time_zone),
        "time_zone": candidate.time_zone,
        "duration_minutes": duration_minutes,
        "token": candidate.token,
        "email": candidate.email,
    }
    return render(request, "CandidateInterviewPage.html", context)
# Add this new view function:

# Update the feedback_page_view to load existing feedback:

# Add some debugging to your view:

@never_cache
def feedback_page_view(request):
    """
    Renders the end interview feedback page with interview data from URL parameters.
    """
    print("Feedback page view called")
    print("Request GET parameters:", request.GET)
    
    # Get data from URL parameters
    candidate_name = request.GET.get('candidate', 'Candidate Name')
    interviewer_name = request.GET.get('interviewer', 'Interviewer Name')
    total_time = request.GET.get('time', '00:00:00')
    candidate_status = request.GET.get('status', 'joined')
    session_id = request.GET.get('session', '')
    
    print(f"Feedback page data: {candidate_name}, {interviewer_name}, {total_time}, {session_id}")
    
    # Get interviewer ID from the logged-in user
    current_interviewer_id = None
    if request.session.get('user_email'):
        try:
            employer = Employer.objects.get(email=request.session.get('user_email'))
            current_interviewer_id = employer.id
            print(f"🔍 Logged-in interviewer ID: {current_interviewer_id}")
        except Employer.DoesNotExist:
            print("⚠️ No authenticated interviewer found for feedback page.")
    else:
        print("⚠️ No session found for feedback page.")
    
    # Try to load existing feedback
    existing_feedback = None
    if session_id:
        try:
            interview_candidate = InterviewCandidate.objects.filter(token=session_id).first()
            if interview_candidate:
                # Try to load existing feedback for this candidate and interviewer
                if current_interviewer_id:
                    existing_feedback = InterviewFeedback.objects.filter(
                        interview_candidate=interview_candidate,
                        interviewer_id=current_interviewer_id
                    ).first()
                else:
                    # If no interviewer ID, just get any feedback for the candidate
                    existing_feedback = InterviewFeedback.objects.filter(
                        interview_candidate=interview_candidate
                    ).first()
        except Exception as e:
            print(f"Error loading existing feedback: {e}")
    
    # Prepare context data
    context = {
        'candidate_name': candidate_name,
        'interviewer_name': interviewer_name,
        'total_time': total_time,
        'candidate_status': candidate_status,
        'session_id': session_id,
        'existing_feedback': existing_feedback,
        'interviewer_id': current_interviewer_id,  # Pass interviewer ID to template
    }
    
    response = render(request, 'Endinterview_feedbackpage.html', context)
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response
# Add this view for handling feedback submission:

# Update the submit_interview_feedback view:

@csrf_exempt
def get_interview_feedback(request):
    """
    Get existing feedback for an interview session.
    """
    if request.method == 'GET':
        session_id = request.GET.get('session_id')
        
        if not session_id:
            return JsonResponse({
                'success': False,
                'error': 'Session ID required'
            }, status=400)
        
        try:
            interview_candidate = InterviewCandidate.objects.filter(token=session_id).first()
            if not interview_candidate:
                return JsonResponse({
                    'success': False,
                    'error': 'Interview session not found'
                }, status=404)
            
            feedback = InterviewFeedback.objects.filter(
                interview_candidate=interview_candidate
            ).first()
            
            if feedback:
                return JsonResponse({
                    'success': True,
                    'feedback': {
                        'solutionApproach': feedback.solution_approach,
                        'codingLanguage': feedback.coding_language,
                        'codeCompleteness': feedback.code_completeness,
                        'useCaseCoverage': feedback.use_case_coverage,
                        'overallRating': feedback.overall_rating,
                        'recommendToHire': feedback.recommend_to_hire,
                        'additionalComments': feedback.additional_comments,
                        'isDraft': feedback.is_draft,
                        'submittedAt': feedback.submitted_at.isoformat(),
                    }
                })
            else:
                return JsonResponse({
                    'success': True,
                    'feedback': None
                })
                
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=500)
    
    return JsonResponse({
        'success': False,
        'error': 'Invalid request method'
    }, status=405)