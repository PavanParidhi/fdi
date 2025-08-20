from operator import ne
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .models import Employer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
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
    # JavaQuestion is commented out in your models.py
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
    "java": None,  # JavaQuestion model is commented out in your models.py
    "python": PythonQuestion,
    "javascript": JavaScriptQuestion,
    "csharp": None,  # CSharpQuestion model doesn't exist in your models.py
    "cpp": None,  # CppQuestion model doesn't exist in your models.py
    "cybersecurity": CybersecurityQuestion_Adv,
    "cybersecurity-adv": CybersecurityQuestion,
    "sql": SQLQuestion,
    "devops": AdvancedDevOpsQuestion,
    "data-science": None,  # DataScienceQuestion model doesn't exist
    "testing": TestingQuestion,
    "sap": SAPSDQuestion,
}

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

            # ... (password validation, etc., remains the same) ...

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
    return render(request, 'register.html', {'flipped': flipped})


def login(request):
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
                return redirect('verify_login_otp')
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

    return render(request, 'register.html', {'flipped': False})


@never_cache
def verify_login_otp(request):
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
            return redirect('home')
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

    return render(request, 'forgot_password.html')

@never_cache
def verify_reset_otp(request):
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
        return render(request, 'home.html', context)
    except Employer.DoesNotExist:
        return redirect('logout')

@never_cache
def logout(request):
    request.session.flush()
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')

@never_cache
def main_page(request):
    return render(request, 'MainPage.html')

@never_cache
def company_profile(request):
    if 'user_id' not in request.session:
        messages.info(request, "Please log in to access this page.")
        return redirect('login')
    return render(request, 'company_profile.html')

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
    assessments = Assessment.objects.prefetch_related('questions').order_by('-id')
    assessment_list = []
    for assessment in assessments:
        questions = assessment.questions.all()
        total_points = sum(q.points or 0 for q in questions)
        # If time is stored as "mm-ss" or "mm:ss", parse it to seconds
        def parse_time(t):
            if not t: return 0
            parts = t.replace('-', ':').split(':')
            if len(parts) == 2:
                return int(parts[0]) * 60 + int(parts[1])
            return int(parts[0])
        total_time_seconds = sum(q.time_limit.total_seconds() if q.time_limit else 0 for q in questions)
        total_time_min = total_time_seconds // 60
        # Compute a display name: if name ends with ' - <digits>' drop the suffix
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
    return render(request, "assessment_library.html", {"assessments": assessment_list})

@never_cache
def assessments_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
 
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
 
    assessments = Assessment.objects.prefetch_related('questions').order_by('-id')
    assessment_list = []
    for assessment in assessments:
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
        })
 
    return render(request, "assessments.html", {
        "assessments": assessment_list,
        "employer": employer   # 👈 now you have logged-in employer details
    })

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

        assessment, created = Assessment.objects.update_or_create(
            name=assignment_name,
            defaults={
                'start_time': start_time_dt,
                'end_time': end_time_dt,
                'time_limit': time_limit_int,
                'language': language,
                'level': level,
            }
        )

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

    assessment = get_object_or_404(Assessment, name=assessment_name)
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
def start_assessment(request):
    """
    Starts the assessment for a candidate using a unique token.
    This view should NOT require authentication as candidates are not logged in.
    IMPORTANT: This view should never redirect to employer pages.
    """
    token = request.GET.get("token")
    
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)

    try:
        invite = get_object_or_404(CandidateInvite, token=token)
        
        if invite.submitted:
            return render(
                request,
                "automatic_pages/thank_you.html",
                {"message": "You have already submitted this assessment."}
            )

        question_ids_in_order = invite.question_order
        
        # Get questions from the assessment's own Question model instead of source models
        assessment_questions = invite.assessment.questions.all()
        questions_dict = {q.id: q for q in assessment_questions}
        questions_in_shuffled_order = [
            questions_dict[qid] for qid in question_ids_in_order if qid in questions_dict
        ]

        # Calculate total seconds from time_limit field
        total_seconds = 0
        for q in questions_in_shuffled_order:
            try:
                # Convert DurationField to total seconds
                if hasattr(q, 'time_limit') and q.time_limit:
                    total_seconds += int(q.time_limit.total_seconds())
                else:
                    total_seconds += 300  # default 5 minutes if no time limit
            except (ValueError, TypeError, AttributeError):
                total_seconds += 300  # default 5 minutes if invalid

        # Clear any employer session data that might interfere
        if 'user_email' in request.session:
            del request.session['user_email']
        
        response = render(request, "candidate_pages/welcome.html", {
            "questions": questions_in_shuffled_order,
            "total_seconds": total_seconds,
            "token": token
        })
        
        # Ensure no redirect headers are set and prevent caching
        response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
        response['Pragma'] = 'no-cache'
        response['Expires'] = '0'
        response['X-Frame-Options'] = 'SAMEORIGIN'
        
        return response
        
    except Exception as e:
        return HttpResponse(f"Error starting assessment: {str(e)}", status=500)

@never_cache
def welcome_view(request):
    token = request.GET.get('token')
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return redirect('automatic_pages/thank_you.html')

    # Clear any employer session data that might interfere
    if 'user_email' in request.session:
        del request.session['user_email']

    response = render(request, 'candidate_pages/welcome.html', {'token': token})
    response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@never_cache
def instructions_view(request):
    token = request.GET.get('token')
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return redirect('automatic_pages/thank_you.html')

    # Clear any employer session data that might interfere
    if 'user_email' in request.session:
        del request.session['user_email']

    response = render(request, 'candidate_pages/instructions.html', {'token': token})
    response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@never_cache
def system_setup_view(request):
    token = request.GET.get('token')
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return redirect('automatic_pages/thank_you.html')

    # Clear any employer session data that might interfere
    if 'user_email' in request.session:
        del request.session['user_email']

    response = render(request, 'candidate_pages/system-setup.html', {'token': token})
    response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@never_cache
def join_interview_view(request):
    token = request.GET.get('token')
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return redirect('automatic_pages/thank_you.html')

    # Clear any employer session data that might interfere
    if 'user_email' in request.session:
        del request.session['user_email']

    response = render(request, 'candidate_pages/join-interview.html', {'token': token})
    response['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

def candidate_assessment(request):
    token = request.GET.get("token")
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)

    invite = get_object_or_404(CandidateInvite, token=token)
    if invite.submitted:
        return redirect('automatic_pages/thank_you.html')  # redirect immediately if already submitted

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
        
        return render(request, "automatic_pages/candidate_assessment.html", {
            "questions": questions_in_shuffled_order,
            "total_seconds": total_seconds,
            "token": token,
            "assessment": assessment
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

            return render(request, "automatic_pages/candidate_assessment.html", {
                "questions": questions_in_shuffled_order,
                "total_seconds": total_seconds,
                "token": token,
                "assessment": assessment
            })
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
                assessment = Assessment.objects.get(name=assessment_name)
                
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

@csrf_exempt
def add_candidate(request):
    """
    Adds a candidate and creates their unique, persistent assessment invitation
    with a token. This is the single point of token generation for a candidate.
    """
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            name = data.get("name")
            email = data.get("email")
            pan_number = data.get("pan_number")
            phone = data.get("phone", "")

            assessment_name = request.session.get('assessment_name')
            if not assessment_name:
                return JsonResponse({"success": False, "error": "Assessment not found in session."})

            if not all([name, email, pan_number]):
                 return JsonResponse({"success": False, "error": "Missing required candidate data."})

            assessment = get_object_or_404(Assessment, name=assessment_name)

            # Save candidate details
            CandidateDetail.objects.update_or_create(
                pan_number=pan_number,
                defaults={'name': name, 'email': email, 'phone': phone}
            )

            # Get assessment configuration
            language = assessment.language
            level = assessment.level
            
            # Handle case where language might be None
            language_lower = safe_lower(language)
            model = MODEL_MAP.get(language_lower)
            mapped_level = LEVEL_MAP.get(level)

            # Add fallback for None values
            if not model or not mapped_level:
                # Set default values if they are None
                if not language:
                    language = 'python'
                    assessment.language = language
                    assessment.save()
                if not assessment.level:
                    assessment.level = 'intermediate'
                    assessment.save()
                
                # Try again with default values
                language_lower = safe_lower(language)
                model = MODEL_MAP.get(language_lower)
                mapped_level = LEVEL_MAP.get(assessment.level)

            if not model or not mapped_level:
                 return JsonResponse({"success": False, "error": f"Invalid config for assessment '{assessment_name}'."})

            # Get the assessment's own questions instead of pulling from source models
            assessment_questions = assessment.questions.all()
            
            if not assessment_questions:
                return JsonResponse({"success": False, "error": f"No questions found for assessment '{assessment_name}'. Please ensure the assessment has questions before inviting candidates."})

            # Get question IDs from the assessment's questions
            question_ids = list(assessment_questions.values_list('id', flat=True))

            # Jumble the questions for this specific candidate
            jumbled_questions = random.sample(question_ids, len(question_ids))

            # Generate a unique token for this invitation
            token = str(uuid.uuid4())

            # Create or update the invitation with the new token and jumbled questions
            CandidateInvite.objects.update_or_create(
                pan_number=pan_number,
                assessment=assessment,
                defaults={
                    "name": name,
                    "email": email,
                    "token": token,
                    "question_order": jumbled_questions
                }
            )

            return JsonResponse({"success": True, "token": token})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})
    return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)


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

    now = datetime.now()
    future_date = now + timedelta(days=7)

    access_date_from = format_date_for_display(now)
    access_date_till = f"{format_date_for_display(future_date)} (IST)"
    
    # Get assessment name from URL parameter or session
    assessment_name = request.GET.get('assessment_name') or request.session.get('assessment_name', 'N/A')
    
    # Store the assessment name in session for later use
    if request.GET.get('assessment_name'):
        request.session['assessment_name'] = assessment_name
    
    removed_questions = request.session.get('removed_questions', [])

    try:
        assessment = Assessment.objects.get(name=assessment_name)
        # Handle case where language might be None
        language = get_assessment_language_safe(assessment)
        model = MODEL_MAP.get(language)
        mapped_level = LEVEL_MAP.get(assessment.level)

        # Add fallback for None values
        if not model or not mapped_level:
            # Set default values if they are None
            if not language:
                language = 'python'
                assessment.language = language
                assessment.save()
            if not assessment.level:
                assessment.level = 'intermediate'
                assessment.save()
            
            # Try again with default values
            model = MODEL_MAP.get(language)
            mapped_level = LEVEL_MAP.get(assessment.level)

        # Calculate number of questions after removals
        if model and mapped_level:
            questions_qs = model.objects.filter(
                difficulty__iexact=mapped_level
            ).exclude(
                question_id__in=removed_questions
            )
            num_questions = questions_qs.count()

            # Calculate total time from all questions
            total_seconds = 0
            for q in questions_qs:
                try:
                    total_seconds += int(float(q.time)) * 60
                except (ValueError, TypeError, AttributeError):
                    total_seconds += 60  # Default to 1 min if not specified
            time_limit = f"{total_seconds // 60} minutes" if total_seconds else "N/A"
        else:
            num_questions = 0
            time_limit = "N/A"

    except (Assessment.DoesNotExist, AttributeError, KeyError):
        num_questions = 0
        time_limit = "N/A"

    return render(request, 'InviteCandidates.html', {
        'employer': employer,
        'assessment_name': assessment_name,
        'number_of_questions': num_questions,
        'time_limit': time_limit,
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

                    CandidateAnswer.objects.create(
                        candidate_invite=invite,
                        question_id=qid,
                        question_order=idx + 1,
                        candidate_option=ua if ua is not None else "",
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
    The URL will be in the format: http://localhost:8001/start-assessment/?token={{token}}
    """
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            candidates_data = data.get("candidates", [])
            assessment_name = data.get("assessment_name", "")
            email_content_template = data.get("email_content", "")

            assessment = get_object_or_404(Assessment, name=assessment_name)

            for candidate in candidates_data:
                pan = candidate.get("pan_number", "")
                name = candidate.get("name", "")
                email = candidate.get("email", "")

                try:
                    # Retrieve the specific invitation created earlier
                    invite = CandidateInvite.objects.get(pan_number=pan, assessment=assessment)
                    token = invite.token
                    jumbled_questions = invite.question_order
                except CandidateInvite.DoesNotExist:
                    # This case handles if a candidate was somehow not added before sending the invite
                    return JsonResponse({"success": False, "error": f"No invitation found for PAN {pan}. Please add the candidate first."})

                context = {
                    "candidate_name": name,
                    "assessment_name": assessment_name,
                    "token": token,  # Token variable for the template
                    "company_name": "FaceDInterview",
                    "number_of_questions": len(jumbled_questions),
                    "start_time": assessment.start_time.strftime("%d %b at %I:%M %p") if assessment.start_time else "any time",
                    "end_time": assessment.end_time.strftime("%d %b at %I:%M %p (IST)") if assessment.end_time else "N/A",
                    "time_limit": f"{assessment.time_limit} minutes" if assessment.time_limit else "Not specified",
                    "id_proof_instruction": "Please have a valid ID proof ready for verification.",
                    "contact_us_email": "support@facedinterview.com",
                }

                template = Template(email_content_template)
                rendered_email = template.render(Context(context))

                # Create plain text version for email clients that don't support HTML
                plain_text_email = f"""
Hi {name},

{assessment_name} has invited you to take an assessment. The details are below:

- Assessment Name: {assessment_name}
- Number of Questions: {len(jumbled_questions)}
- Start Date: {assessment.start_time.strftime('%d %b at %I:%M %p') if assessment.start_time else 'any time'}
- End Date: {assessment.end_time.strftime('%d %b at %I:%M %p (IST)') if assessment.end_time else 'N/A'}
- Time limit: {f'{assessment.time_limit} minutes' if assessment.time_limit else 'Not specified'}

To start your assessment, please click on the following link:
http://localhost:8001/start-assessment/?token={token}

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


        # Always create a new assessment. Wrap in try/except because the DB
        # may still have a unique constraint during transition.
        try:
            assessment = Assessment.objects.create(
                name=assessment_name,
                language='python',  # Default language
                level='intermediate',  # Default level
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
            question_text = q.get('questionTextFull', '')
            if not question_text:
                question_text = q.get('questionText', '')
            if not question_text:
                question_text = f"Question {len(assessment.questions.all()) + 1} - Please provide question text"
            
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
            for idx, opt_text in enumerate(q.get('options', [])):
                Option.objects.create(
                    question=question,
                    text=opt_text,
                    is_correct=idx in q.get('correctAnswers', [])
                )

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
    
    return render(request, "automatic_pages/thank_you.html", {
        "token": token,
        "message": message
    })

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
 
    return redirect("automatic_pages/thank_you")

def candidateinformation_view(request):
    # Session and Employer check
    if not request.session.get('user_email'):
        return redirect('login')
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

    # Get all candidates
    candidates = CandidateInvite.objects.all()
    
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
    if request.method != 'POST':
        return JsonResponse({"status": "error", "error_message": "Invalid request method"})
 
    data = json.loads(request.body)
    id_number = data.get('id_number', '').strip().upper()
    id_type = data.get('id_type', '').strip().lower()
 
    if id_type not in ID_PATTERNS:
        return JsonResponse({"status": "error", "error_message": "Unsupported ID type"})
 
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
 
 
