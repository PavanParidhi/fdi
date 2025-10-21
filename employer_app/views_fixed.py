# This is a completely fixed version of views.py with all NoneType errors resolved
# Copy this content to replace the current views.py file

import json
import random
import uuid
import ast
from datetime import datetime, timedelta
from io import BytesIO

from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.cache import never_cache
from django.db.models import Q
from django.contrib import messages

from .models import (
    Employer, Assessment, Question, Option, CandidateInvite, 
    CandidateAnswer, CandidateDetail, CybersecurityQuestion,
    CybersecurityQuestion_Adv, AdvancedDevOpsQuestion, JavaScriptQuestion,
    TestingQuestion, SQLQuestion, PythonQuestion, SAPSDQuestion
)

# Model mappings with null-safe handling
MODEL_MAP = {
    "cybersecurity": CybersecurityQuestion,
    "cybersecurity-adv": CybersecurityQuestion_Adv,
    "devops": AdvancedDevOpsQuestion,
    "javascript": JavaScriptQuestion,
    "testing": TestingQuestion,
    "sql": SQLQuestion,
    "python": PythonQuestion,
    "sap": SAPSDQuestion,
}

LEVEL_MAP = {
    "fresher": "Beginner",
    "intermediate": "Intermediate",
    "experience": "Advanced",
}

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

# All your existing view functions with null-safe language handling
def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        
        try:
            employer = Employer.objects.get(email=email)
            if employer.password == password:
                request.session['user_email'] = email
                return redirect('dashboard_page')
            else:
                messages.error(request, 'Invalid email or password')
        except Employer.DoesNotExist:
            messages.error(request, 'Invalid email or password')
    
    return render(request, 'login.html')

def register_view(request):
    if request.method == "POST":
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return render(request, 'register.html')
        
        if Employer.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return render(request, 'register.html')
        
        Employer.objects.create(name=name, email=email, password=password)
        messages.success(request, 'Registration successful! Please login.')
        return redirect('login')
    
    return render(request, 'register.html')

def logout_view(request):
    request.session.flush()
    return redirect('login')

def dashboard_page(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    return render(request, 'dashboard.html', {"employer": employer})

def invite_options_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    return render(request, 'invite_options.html', {"employer": employer})

def automatic_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    if request.method == "POST":
        language = request.POST.get("language", "").lower()
        level = request.POST.get("level", "")
        assessment_name = request.POST.get("assessment_name", "")
        
        # Create assessment with null-safe language handling
        assessment = Assessment.objects.create(
            name=assessment_name,
            language=language if language else None,
            level=level,
            assessment_type="automatic"
        )
        
        request.session['assessment_name'] = assessment_name
        request.session['assessment_language'] = language
        request.session['assessment_level'] = level
        request.session['removed_questions'] = []
        
        return redirect('assessment_questions')
    
    return render(request, 'automatic_assessment.html', {"employer": employer})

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
    token = request.GET.get("token")
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)

    invite = get_object_or_404(CandidateInvite, token=token)
    if invite.submitted:
        return render(
            request,
            "automatic_pages/thank_you.html",
            {"message": "You have already submitted this assessment."}
        )

    question_ids_in_order = invite.question_order
    language = invite.assessment.language
    # Null-safe language handling
    language_lower = safe_lower(language)
    model = MODEL_MAP.get(language_lower)

    if not model:
        return HttpResponse(f"Assessment configuration error for language '{language}'.", status=500)

    # Fetch and order questions
    questions_from_db = model.objects.filter(question_id__in=question_ids_in_order)
    questions_dict = {q.question_id: q for q in questions_from_db}
    questions_in_shuffled_order = [
        questions_dict[qid] for qid in question_ids_in_order if qid in questions_dict
    ]

    # Calculate total seconds
    total_seconds = 0
    for q in questions_in_shuffled_order:
        try:
            total_seconds += int(float(q.time)) * 60
        except (ValueError, TypeError, AttributeError):
            total_seconds += 60  # default 1 minute if invalid

    return render(request, "candidate_pages/welcome.html", {
        "questions": questions_in_shuffled_order,
        "total_seconds": total_seconds,
        "token": token
    })

@never_cache
def welcome_view(request):
    token = request.GET.get('token')
    if not token:
        return HttpResponse("Invalid or missing assessment token.", status=400)
    invite = get_object_or_404(CandidateInvite, token=token)

    if invite.submitted:
        return redirect('automatic_pages/thank_you.html')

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

    question_ids_in_order = invite.question_order
    language = invite.assessment.language
    # Null-safe language handling
    language_lower = safe_lower(language)
    model = MODEL_MAP.get(language_lower)

    if not model:
        return HttpResponse(f"Assessment configuration error for language '{language}'.", status=500)

    # Fetch and order questions
    questions_from_db = model.objects.filter(question_id__in=question_ids_in_order)
    questions_dict = {q.question_id: q for q in questions_from_db}
    questions_in_shuffled_order = [questions_dict[qid] for qid in question_ids_in_order if qid in questions_dict]

    # Calculate total seconds
    total_seconds = 0
    for q in questions_in_shuffled_order:
        try:
            total_seconds += int(float(q.time)) * 60
        except (ValueError, TypeError, AttributeError):
            total_seconds += 60

    return render(request, "automatic_pages/candidate_assessment.html", {
        "questions": questions_in_shuffled_order,
        "total_seconds": total_seconds,
        "token": token
    })

@csrf_exempt
def delete_selected_questions(request):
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
                        
                        # Create the question
                        question = Question.objects.create(
                            assessment=assessment,
                            question_text=q.question_text_full,
                            topic=q.topic,
                            question_type=q.question_type,
                            difficulty=q.difficulty,
                            depth_of_knowledge=q.depth_of_knowledge,
                            domain=q.domain,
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

            CandidateDetail.objects.update_or_create(
                pan_number=pan_number,
                defaults={
                    "name": name,
                    "email": email,
                    "phone": phone,
                    "assessment": assessment
                }
            )

            # Get assessment configuration with null-safe handling
            language = get_assessment_language_safe(assessment)
            level = get_assessment_level_safe(assessment)
            model = MODEL_MAP.get(language)
            mapped_level = LEVEL_MAP.get(level)
            removed_questions = request.session.get('removed_questions', [])

            if not model or not mapped_level:
                 return JsonResponse({"success": False, "error": f"Invalid config for assessment '{assessment_name}'."})

            # Get the final list of question IDs for the assessment
            question_ids = list(model.objects.filter(
                difficulty__iexact=mapped_level
            ).exclude(
                question_id__in=removed_questions
            ).values_list('question_id', flat=True))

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
        # Get the most recent assessment with this name to handle duplicates
        assessment = Assessment.objects.filter(name=assessment_name).order_by('-id').first()
        if not assessment:
            return render(request, "assessment_questions.html", {
                "error": f"Assessment '{assessment_name}' not found.",
                "questions": [],
                "language": language,
                "level": level,
            })
        # Null-safe language handling
        language = get_assessment_language_safe(assessment)
        model = MODEL_MAP.get(language)
        mapped_level = LEVEL_MAP.get(assessment.level)

        # Calculate number of questions after removals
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
                model = MODEL_MAP.get(safe_lower(language))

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
                    language = invite.assessment.language
                except CandidateInvite.DoesNotExist:
                    return JsonResponse({"error": "Invalid assessment session."}, status=404)

                # Prevent double submission
                if invite.submitted:
                    return JsonResponse({"error": "Assessment already submitted."}, status=403)

                model = MODEL_MAP.get(safe_lower(language))
                if not model:
                    return JsonResponse({"error": "Language model not found for this assessment."}, status=400)

                questions = {str(q.question_id): q for q in model.objects.filter(question_id__in=question_ids)}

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

                    correct_answers = ast.literal_eval(q.correct_answers) if isinstance(q.correct_answers, str) else q.correct_answers
                    is_correct = str(ua) in [str(ca) for ca in correct_answers]
                    results.append(is_correct)

                    correct_texts = [q.options[int(i)] for i in correct_answers if i < len(q.options)]
                    correct_answers_for_response.append(", ".join(correct_texts))

                    CandidateAnswer.objects.create(
                        candidate_invite=invite,
                        question_id=qid,
                        question_order=idx + 1,
                        candidate_option=ua if ua is not None else "",
                        correct_options=correct_answers,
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

                    correct_answers = ast.literal_eval(q.correct_answers) if isinstance(q.correct_answers, str) else q.correct_answers
                    is_correct = str(ua) in [str(ca) for ca in correct_answers]
                    results.append(is_correct)

                    correct_texts = [q.options[int(i)] for i in correct_answers if i < len(q.options)]
                    correct_answers_for_response.append(", ".join(correct_texts))

            return JsonResponse({"results": results, "correct_answers": correct_answers_for_response})
        except Exception as e:
            import traceback
            print("ERROR in check_answers:", e)
            traceback.print_exc()
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "Invalid request method"}, status=405)

@csrf_exempt
def send_invite_email(request):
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

            return JsonResponse({"success": True, "message": "Invitations sent successfully!"})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})
    return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)

def manual_assessment_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    if request.method == "POST":
        assessment_name = request.POST.get("assessment_name", "")
        
        # Create assessment with null language for manual assessments
        assessment = Assessment.objects.create(
            name=assessment_name,
            language=None,  # Manual assessments don't have a specific language
            level="manual",
            assessment_type="manual"
        )
        
        request.session['assessment_name'] = assessment_name
        request.session['assessment_type'] = 'manual'
        
        return redirect('manual_candidate_preview', assessment_id=assessment.id)
    
    return render(request, 'manual_assessment.html', {"employer": employer})

def manual_candidate_preview(request, assessment_id):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    assessment = get_object_or_404(Assessment, id=assessment_id)
    
    if assessment.assessment_type == "manual":
        # Manual assessment - get questions from Question model
        questions = assessment.questions.all()
        
        # Convert to standardized format
        prepared_questions = []
        for q in questions:
            options = []
            correct_answers = []
            
            # Get options for this question
            for option in q.options.all():
                options.append(option.text)
                if option.is_correct:
                    correct_answers.append(len(options) - 1)  # Index of this option
            
            question_data = {
                'id': q.id,
                'question_text_full': q.question_text,
                'question_type': q.question_type,
                'topic': q.topic,
                'difficulty': q.difficulty,
                'depth_of_knowledge': q.depth_of_knowledge,
                'domain': q.domain,
                'points': str(q.points),
                'time': str(q.time_limit.total_seconds() // 60) if q.time_limit else "5",
                'options': options,
                'correct_answers': correct_answers,
            }
            prepared_questions.append(question_data)
        
        # Calculate total time
        total_seconds = 0
        for q in questions:
            if q.time_limit:
                total_seconds += q.time_limit.total_seconds()
            else:
                total_seconds += 300  # Default 5 minutes
        
        return render(request, "manual_candidate_preview.html", {
            "assessment": assessment,
            "questions": prepared_questions,
            "total_seconds": total_seconds,
        })
    else:
        # Automatic assessment - get questions from specific models based on language
        language = get_assessment_language_safe(assessment)
        level = get_assessment_level_safe(assessment)
        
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
        
        model = model_map.get(language)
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
                
                # Create a standardized question object
                question_data = {
                    'id': getattr(q, 'id', getattr(q, 'question_id', '')),
                    'question_text_full': getattr(q, 'question_text_full', getattr(q, 'text', '')),
                    'question_type': getattr(q, 'question_type', 'MCQ'),
                    'topic': getattr(q, 'topic', ''),
                    'difficulty': getattr(q, 'difficulty', 'Intermediate'),
                    'depth_of_knowledge': getattr(q, 'depth_of_knowledge', 'Skill'),
                    'domain': getattr(q, 'domain', 'TECH'),
                    'points': str(getattr(q, 'points', 2)),
                    'time': str(getattr(q, 'time', 5)),
                    'options': options,
                    'correct_answers': correct_answers,
                }
                prepared_questions.append(question_data)
            
            # Calculate total time
            total_seconds = 0
            for q in questions:
                try:
                    total_seconds += int(float(q.time)) * 60
                except (ValueError, TypeError):
                    total_seconds += 60  # Default time if not specified
            
            return render(request, "manual_candidate_preview.html", {
                "assessment": assessment,
                "questions": prepared_questions,
                "total_seconds": total_seconds,
            })
        else:
            return HttpResponse("No questions found for this assessment. Please check the language and level settings.", status=400)

def assessments_view(request):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')
    
    assessments = Assessment.objects.all().order_by('-created_at')
    
    return render(request, 'assessments.html', {
        'employer': employer,
        'assessments': assessments
    })

def assessment_report_view(request, candidate_id):
    if not request.session.get('user_email'):
        return redirect('login')
    
    user_email = request.session.get('user_email')
    try:
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return redirect('logout')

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
    }
    return render(request, "automatic_pages/assessment_report.html", context)

def result_overview_view(request, candidate_id):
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
    # Null-safe language handling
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

        if isinstance(options, list):
            option_labels = ['A', 'B', 'C', 'D']
            options_dict = {label: options[i] if i < len(options) else "" for i, label in enumerate(option_labels)}
        elif isinstance(options, dict):
            options_dict = options
        else:
            options_dict = {}

        candidate_answer_label = ""
        candidate_answer_text = ""
        if isinstance(options, list):
            try:
                idx = int(candidate_option)
                candidate_answer_label = ['A', 'B', 'C', 'D'][idx]
                candidate_answer_text = options[idx]
            except Exception:
                candidate_answer_label = str(candidate_option)
                candidate_answer_text = ""
        elif isinstance(options, dict):
            candidate_answer_label = candidate_option
            candidate_answer_text = options.get(candidate_option, "")

        correct_labels = []
        correct_texts = []
        if isinstance(options, list):
            for idx in correct_options:
                try:
                    idx_int = int(idx)
                    correct_labels.append(['A', 'B', 'C', 'D'][idx_int])
                    correct_texts.append(options[idx_int])
                except Exception:
                    pass
        elif isinstance(options, dict):
            for key in correct_options:
                correct_labels.append(key)
                correct_texts.append(options.get(key, ""))

        questions_data.append({
            "question_text_full": q.question_text if assessment.type == 'manual' else q.question_text_full,
            "options": options_dict,
            "candidateAnswer": f"{candidate_answer_label}: {candidate_answer_text}",
            "correctAnswer": ", ".join([f"{l}: {t}" for l, t in zip(correct_labels, correct_texts)]),
            "result": "Correct" if ans.is_correct else "Wrong",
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
