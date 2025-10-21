# assessment/views.py

import json
import re
from django.urls import reverse
from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.cache import never_cache
from .models import Assessment, Question as AssessQuestion, TestCase as AssessTestCase
from .models import CodingCandidateInvite as AssessCandidateInvite
try:
    # Source library questions live in employer_app
    from employer_app.models import Question as SrcCodequestion, SQLQuestion as SrcSQLQuestion, TestCase as SrcTestCase
except Exception:
    SrcCodequestion = None
    SrcSQLQuestion = None
    SrcTestCase = None

def assessment_home(request):
    """
    Renders the initial assessment creation choice page.
    """
    return render(request, 'coding/Coding_Assessment.html')

def difficulty_choice(request):
    """
    Renders the page for selecting the difficulty level.
    """
    return render(request, 'coding/Difficulty_levels.html')

def review_selection(request):
    """
    Renders the final review page for the selected questions.
    Handles both manual question creation and automatic selection from library.
    """
    import json
    
    context = {}
    
    # Check if there's a recently created question from manual creation
    # Only set recent_question if there are no library selections
    recent_question_id = request.session.get('recent_question_id')
    if recent_question_id:
        try:
            recent_question = AssessQuestion.objects.get(id=recent_question_id)
            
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
            context['recent_question'] = recent_question  # Keep for backward compatibility
            # Clear the session after retrieving the question
            del request.session['recent_question_id']
        except AssessQuestion.DoesNotExist:
            pass
    
    return render(request, 'coding/Review_Page.html', context)


@csrf_exempt
def manual_question_create(request):
    """
    Handles both rendering the manual question creation form and processing
    the POST request to save a new question.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            difficulty = data.get('difficulty') 

            tags = data.get('tags', '')
            selected_topics = data.get('selected_topics', [])
            if selected_topics:
                topics_str = ', '.join(selected_topics)
                tags = f"{tags}, {topics_str}" if tags else topics_str
            
            # --- FIX: Domain is now always 'Tech'. The language is stored in allowed_languages ---
            selected_languages = data.get('selected_languages', [])
            domain = 'Programming' # Default domain for coding questions

            # Get the employer from session
            employer = None
            user_email = request.session.get('user_email')
            if user_email:
                try:
                    from employer_app.models import Employer
                    employer = Employer.objects.get(email=user_email)
                except:
                    pass

            # Create a coding question using the Question model
            question = Question.objects.create(
                title=data.get('title', 'Untitled Question'),
                description=data.get('description', ''),
                difficulty=difficulty,
                depth_of_knowledge=data.get('depth_of_knowledge', 'Skill & Concept'),
                points=data.get('points', 1),
                time_to_answer=data.get('time_to_answer', '00:05:00'),
                domain=domain,
                tags=tags,
                hint=data.get('hint', ''),
                instructions=data.get('instructions', ''),
                available_in_interview=data.get('available_in_interview', False),
                enable_watermark=data.get('enable_watermark', True),
                deliver_fullscreen=data.get('deliver_fullscreen', False),
                selected_topics=json.dumps(selected_topics) if selected_topics else None,
                allowed_languages=json.dumps(selected_languages) if selected_languages else None,
                code_stubs=json.dumps(data.get('code_stubs', {})) if data.get('code_stubs') else None,
                employer=employer
            )

            test_cases_data = data.get('test_cases', [])
            for tc_data in test_cases_data:
                from assessment.models import TestCase
                TestCase.objects.create(
                    question=question,
                    description=tc_data.get('description', ''),
                    input_data=tc_data.get('input_data', ''),
                    output_data=tc_data.get('output_data', ''),
                    categories=tc_data.get('categories', ''),
                    weightage=tc_data.get('weightage', 1.0)
                )
            
            # Redirect to review page with the newly created question
            # Store the question ID in session for review page to access
            request.session['recent_question_id'] = question.id
            
            # Redirect to the coding review page URL
            redirect_url = '/coding/review-page/'
            
            return JsonResponse({'status': 'success', 'message': 'Question saved successfully!', 'redirect_url': redirect_url})

        except Exception as e:
            # Log the full error for debugging
            print(f"Error saving question: {e}") 
            import traceback
            traceback.print_exc()
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)

    return render(request, 'coding/Question_Coding.html')


def question_library(request):
    """
    Renders the coding library page. Data is fetched by a separate API call.
    """
    print("DEBUG: Assessment app coding_library view called!")
    print(f"DEBUG: Request path: {request.path}")
    print(f"DEBUG: Request GET params: {request.GET}")
    return render(request, 'coding/Coding_Library.html')

def get_questions_api(request):
    """
    API endpoint to fetch questions, filterable by difficulty level.
    If no level is specified, it returns all questions.
    """
    # Get the logged-in employer
    user_email = request.session.get('user_email')
    employer = None
    if user_email:
        try:
            from employer_app.models import Employer
            employer = Employer.objects.get(email=user_email)
        except Exception as e:
            pass
    
    level = request.GET.get('level', None)

    # FIX: Use SrcCodequestion and SrcSQLQuestion from employer_app, and local AssessQuestion
    if SrcCodequestion is None and SrcSQLQuestion is None and AssessQuestion.objects.count() == 0:
        return JsonResponse({'questions': [], 'message': 'No questions found'})

    # Get programming questions
    programming_questions = []
    if SrcCodequestion is not None:
        programming_questions = SrcCodequestion.objects.all()
        print(f"DEBUG: Total programming questions before filtering: {programming_questions.count()}")
        
        # Filter by difficulty level ONLY if a level is provided
        if level and level != 'all':
            if level == 'beginner':
                programming_questions = programming_questions.filter(difficulty='Basic')
                print(f"DEBUG: Filtering programming questions for beginner level: Basic")
            elif level == 'intermediate':
                programming_questions = programming_questions.filter(difficulty='Intermediate')
                print(f"DEBUG: Filtering programming questions for intermediate level: Intermediate")
            elif level == 'advanced':
                programming_questions = programming_questions.filter(difficulty='Advanced')
                print(f"DEBUG: Filtering programming questions for advanced level: Advanced")
        
        programming_questions = programming_questions.order_by('-id')

    # Get SQL questions
    sql_questions = []
    if SrcSQLQuestion is not None:
        sql_questions = SrcSQLQuestion.objects.all()
        print(f"DEBUG: Total SQL questions before filtering: {sql_questions.count()}")
        
        # Filter by difficulty level ONLY if a level is provided
        if level and level != 'all':
            if level == 'beginner':
                sql_questions = sql_questions.filter(difficulty='Basic')
                print(f"DEBUG: Filtering SQL questions for beginner level: Basic")
            elif level == 'intermediate':
                sql_questions = sql_questions.filter(difficulty='Intermediate')
                print(f"DEBUG: Filtering SQL questions for intermediate level: Intermediate")
            elif level == 'advanced':
                sql_questions = sql_questions.filter(difficulty='Advanced')
                print(f"DEBUG: Filtering SQL questions for advanced level: Advanced")
        
        sql_questions = sql_questions.order_by('-id')

    # Get questions from assessment app's own Question model
    # Filter to show only employer's questions (strict isolation)
    if employer:
        assessment_questions = AssessQuestion.objects.filter(employer=employer)
    else:
        # If no employer is logged in, show no questions
        assessment_questions = AssessQuestion.objects.none()
    
    print(f"DEBUG: Total assessment questions before filtering: {assessment_questions.count()}")
    
    # Filter by difficulty level ONLY if a level is provided
    if level and level != 'all':
        if level == 'beginner':
            assessment_questions = assessment_questions.filter(difficulty='Basic')
            print(f"DEBUG: Filtering assessment questions for beginner level: Basic")
        elif level == 'intermediate':
            assessment_questions = assessment_questions.filter(difficulty='Intermediate')
            print(f"DEBUG: Filtering assessment questions for intermediate level: Intermediate")
        elif level == 'advanced':
            assessment_questions = assessment_questions.filter(difficulty='Advanced')
            print(f"DEBUG: Filtering assessment questions for advanced level: Advanced")
    
    assessment_questions = assessment_questions.order_by('-id')

    print(f"DEBUG: Programming questions after filtering: {len(programming_questions)}")
    print(f"DEBUG: SQL questions after filtering: {len(sql_questions)}")
    print(f"DEBUG: Assessment questions after filtering: {len(assessment_questions)}")

    questions_list = []
    
    # Process programming questions
    for q in programming_questions:
        allowed_languages = []
        # FIX: Use SrcTestCase for test cases
        test_cases = []
        if SrcTestCase is not None:
            test_cases = list(SrcTestCase.objects.filter(question_id=q.id).values(
                'description', 'input_data', 'output_data', 'categories', 'weightage'
            ))
        questions_list.append({
            'id': q.id,
            'title': q.question_text[:80] + '...' if len(q.question_text) > 80 else q.question_text,
            'description': q.question_text,  # Use question_text as description
            'difficulty': q.difficulty,
            'points': q.points,
            'time_to_answer': str(q.time_limit),  # Convert DurationField to string
            'hint': '',  # No hints field in employer_app Question model
            'domain': 'Programming',
            'allowed_languages': allowed_languages,
            'test_cases': test_cases
        })
    
    # Process SQL questions
    for q in sql_questions:
        allowed_languages = ['sql']  # SQL questions have SQL as allowed language
        test_cases = []  # SQL questions might not have test cases in the same format
        questions_list.append({
            'id': f"sql_{q.id}",  # Prefix to avoid ID conflicts
            'title': q.question_text_full[:80] + '...' if len(q.question_text_full) > 80 else q.question_text_full,
            'description': q.question_text_full,
            'difficulty': q.difficulty,
            'points': int(q.points) if q.points.isdigit() else 1,
            'time_to_answer': q.time,
            'hint': '',
            'domain': 'SQL',
            'allowed_languages': allowed_languages,
            'test_cases': test_cases
        })
    
    # Process assessment app questions
    for q in assessment_questions:
        # Get test cases for this question
        test_cases = []
        for tc in q.test_cases.all():
            test_cases.append({
                'description': tc.description or '',
                'input_data': tc.input_data or '',
                'output_data': tc.output_data or '',
                'categories': tc.categories or '',
                'weightage': tc.weightage or 0
            })
        
        # Determine domain based on allowed_languages
        domain = 'Programming'  # Default
        allowed_languages = []
        if q.allowed_languages:
            try:
                allowed_languages = json.loads(q.allowed_languages)
                if 'sql' in allowed_languages:
                    domain = 'SQL'
            except:
                pass
        
        questions_list.append({
            'id': q.id,
            'title': q.title[:80] + '...' if len(q.title) > 80 else q.title,
            'description': q.description,
            'difficulty': q.difficulty,
            'points': q.points,
            'time_to_answer': q.time_to_answer,
            'hint': q.hint or '',
            'domain': domain,
            'allowed_languages': allowed_languages,
            'test_cases': test_cases
        })

    return JsonResponse({'questions': questions_list})


def list_assessments_api(request):
    """
    API endpoint to fetch assessments for the logged-in employer.
    Returns a list of assessments with basic details.
    """
    # Check if user is authenticated
    user_email = request.session.get('user_email')
    if not user_email:
        return JsonResponse({"error": "Authentication required"}, status=401)
    
    try:
        from employer_app.models import Employer
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return JsonResponse({"error": "Employer not found"}, status=404)
    
    # Get assessments for this employer only (strict isolation)
    assessments = Assessment.objects.filter(employer=employer).order_by('-created_at')
    
    assessments_list = []
    for assessment in assessments:
        assessments_list.append({
            'id': assessment.id,
            'type': assessment.type,
            'timer': assessment.timer,
            'created_at': assessment.created_at.isoformat(),
            'total_questions': assessment.questions.count(),
            'is_owner': True  # All assessments shown are owned by the current user
        })
    
    return JsonResponse({'assessments': assessments_list})


def list_candidate_invites_api(request, assessment_id):
    """
    API endpoint to fetch candidate invites for a specific assessment.
    Only the assessment owner can access this data.
    """
    # Check if user is authenticated
    user_email = request.session.get('user_email')
    if not user_email:
        return JsonResponse({"error": "Authentication required"}, status=401)
    
    try:
        from employer_app.models import Employer
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return JsonResponse({"error": "Employer not found"}, status=404)
    
    # Get the assessment and verify ownership (only user's own assessments)
    assessment = Assessment.objects.filter(id=assessment_id, employer=employer).first()
    if not assessment:
        return JsonResponse({"error": "Assessment not found or access denied"}, status=404)
    
    # Get candidate invites for this assessment
    invites = CodingCandidateInvite.objects.filter(assessment=assessment).order_by('-created_at')
    
    invites_list = []
    for invite in invites:
        invites_list.append({
            'id': invite.id,
            'name': invite.name,
            'email': invite.email,
            'pan_number': invite.pan_number,
            'phone': invite.phone,
            'token': invite.token,
            'start_time': invite.start_time.isoformat() if invite.start_time else None,
            'end_time': invite.end_time.isoformat() if invite.end_time else None,
            'time_zone': invite.time_zone,
            'created_at': invite.created_at.isoformat(),
            'updated_at': invite.updated_at.isoformat()
        })
    
    return JsonResponse({'invites': invites_list})


def list_assessment_submissions_api(request, assessment_id):
    """
    API endpoint to fetch submissions for a specific assessment.
    Only the assessment owner can access this data.
    """
    # Check if user is authenticated
    user_email = request.session.get('user_email')
    if not user_email:
        return JsonResponse({"error": "Authentication required"}, status=401)
    
    try:
        from employer_app.models import Employer
        employer = Employer.objects.get(email=user_email)
    except Employer.DoesNotExist:
        return JsonResponse({"error": "Employer not found"}, status=404)
    
    # Get the assessment and verify ownership (only user's own assessments)
    assessment = Assessment.objects.filter(id=assessment_id, employer=employer).first()
    if not assessment:
        return JsonResponse({"error": "Assessment not found or access denied"}, status=404)
    
    # Get submissions for this assessment
    submissions = Submission.objects.filter(assessment=assessment).order_by('-submitted_at')
    
    submissions_list = []
    for submission in submissions:
        submissions_list.append({
            'id': submission.id,
            'candidate_email': submission.candidate_email,
            'submitted_at': submission.submitted_at.isoformat(),
            'has_pdf': bool(submission.pdf_file),
            'pdf_url': submission.pdf_file.url if submission.pdf_file else None
        })
    
    return JsonResponse({'submissions': submissions_list})


@csrf_exempt
def create_assessment(request):
    """
    POST: { "question_ids": [1,2,3], "timer": 3600 }
    Returns: { "assessment_id": 123 }
    """
    if request.method == "POST":
        try:
            # Check if user is authenticated (for employer_app session-based auth)
            if not request.session.get('user_email'):
                return JsonResponse({"error": "Authentication required"}, status=401)
            
            data = json.loads(request.body)
            question_ids = data.get("question_ids", [])
            timer = data.get("timer", 3600)
            
            print(f"DEBUG: Creating assessment with question_ids: {question_ids}, timer: {timer}")
            
            if not question_ids:
                return JsonResponse({"error": "No questions selected"}, status=400)

            # Get the logged-in employer
            user_email = request.session.get('user_email')
            employer = None
            if user_email:
                try:
                    from employer_app.models import Employer
                    employer = Employer.objects.get(email=user_email)
                except:
                    pass

            # Create the assessment shell first
            assessment = Assessment.objects.create(
                name=f"Coding Assessment - {len(question_ids)} questions",  # Provide a default name
                timer=timer,
                type='automatic',  # Set type to automatic for assessment app created assessments
                employer=employer  # Associate with the logged-in employer
            )

            # If the incoming ids refer to employer_app questions, map them into
            # local assessment.models.Question and assessment.models.TestCase
            created_question_ids = []
            
            # Handle programming questions from external source
            if SrcCodequestion is not None:
                src_questions = list(SrcCodequestion.objects.filter(id__in=question_ids))
                for src in src_questions:
                    dst = AssessQuestion.objects.create(
                        title=getattr(src, 'question_text', 'Untitled'),
                        description=getattr(src, 'question_text', ''),
                        difficulty=getattr(src, 'difficulty', 'Basic'),
                        depth_of_knowledge=getattr(src, 'depth_of_knowledge', 'Skill & Concept'),
                        points=getattr(src, 'points', 1),
                        time_to_answer=str(getattr(src, 'time_limit', '00:10:00')),
                        domain='Programming',
                        tags=getattr(src, 'topic', ''),
                        hint='',
                        instructions='',
                        available_in_interview=False,
                        enable_watermark=True,
                        deliver_fullscreen=False,
                        selected_topics=json.dumps([]),
                        allowed_languages=None,
                        code_stubs=None,
                    )
                    # Copy test cases
                    if SrcTestCase is not None:
                        for stc in SrcTestCase.objects.filter(question=src):
                            AssessTestCase.objects.create(
                                question=dst,
                                description=getattr(stc, 'description', ''),
                                input_data=getattr(stc, 'input_data', ''),
                                output_data=getattr(stc, 'output_data', ''),
                                categories=getattr(stc, 'categories', None),
                                weightage=getattr(stc, 'weightage', None),
                            )
                    created_question_ids.append(dst.id)
            
            # Handle SQL questions (check for sql_ prefixed IDs)
            if SrcSQLQuestion is not None:
                sql_question_ids = [qid for qid in question_ids if str(qid).startswith('sql_')]
                if sql_question_ids:
                    # Extract actual SQL question IDs
                    actual_sql_ids = [int(qid.replace('sql_', '')) for qid in sql_question_ids]
                    src_sql_questions = list(SrcSQLQuestion.objects.filter(id__in=actual_sql_ids))
                    for src in src_sql_questions:
                        dst = AssessQuestion.objects.create(
                            title=getattr(src, 'question_text_full', 'Untitled'),
                            description=getattr(src, 'question_text_full', ''),
                            difficulty=getattr(src, 'difficulty', 'Basic'),
                            depth_of_knowledge=getattr(src, 'depth_of_knowledge', 'Skill & Concept'),
                            points=int(getattr(src, 'points', 1)) if str(getattr(src, 'points', 1)).isdigit() else 1,
                            time_to_answer=getattr(src, 'time', '00:10:00'),
                            domain='SQL',
                            tags=getattr(src, 'topic', ''),
                            hint='',
                            instructions='',
                            available_in_interview=False,
                            enable_watermark=True,
                            deliver_fullscreen=False,
                            selected_topics=json.dumps([]),
                            allowed_languages=json.dumps(['sql']),
                            code_stubs=None,
                        )
                        created_question_ids.append(dst.id)

            # If nothing was mapped, assume ids already point to assessment.models.Question
            if not created_question_ids:
                created_question_ids = list(AssessQuestion.objects.filter(id__in=question_ids).values_list('id', flat=True))

            if created_question_ids:
                assessment.questions.set(AssessQuestion.objects.filter(id__in=created_question_ids))
            assessment.save()

            print(f"DEBUG: Successfully created assessment with ID: {assessment.id}")
            return JsonResponse({"assessment_id": assessment.id})
        
        except Exception as e:
            print(f"DEBUG: Error creating assessment: {str(e)}")
            import traceback
            traceback.print_exc()
            return JsonResponse({"error": f"Failed to create assessment: {str(e)}"}, status=500)
    
    return JsonResponse({"error": "Method not allowed"}, status=405)

def get_assessment(request, assessment_id):
    """
    GET: Returns assessment details for candidate.
    """
    try:
        # Get the logged-in employer for security check
        user_email = request.session.get('user_email')
        employer = None
        if user_email:
            try:
                from employer_app.models import Employer
                employer = Employer.objects.get(email=user_email)
            except:
                pass
        
        # If employer is logged in, only allow access to their own assessments
        if employer:
            assessment = Assessment.objects.filter(id=assessment_id, employer=employer).first()
            if not assessment:
                return JsonResponse({"error": "Assessment not found or access denied"}, status=404)
        else:
            return JsonResponse({"error": "Authentication required"}, status=401)
        questions = []
        for q in assessment.questions.all():
            questions.append({
                "id": q.id,
                "title": q.title,
                "description": q.description,
                "hint": getattr(q, "hint", ""),
                "test_cases": [
                    {
                        "input_data": tc.input_data,
                        "output_data": tc.output_data
                    }
                    for tc in q.test_cases.all()
                ]
            })
        return JsonResponse({
            "timer": assessment.timer,
            "questions": questions
        })
    except Assessment.DoesNotExist:
        return JsonResponse({"error": "Assessment not found"}, status=404)

def assessment_start(request, assessment_id):
    """
    Renders the candidate's assessment page (compiler) for a given assessment_id.
    This uses the integrated compiler UI template that talks to Django endpoints.
    """
    print(f"DEBUG: assessment_start called with assessment_id={assessment_id}")
    try:
        from assessment.models import Assessment, Question, TestCase
        print(f"DEBUG: Models imported successfully")
        
        # Get the assessment
        assessment = Assessment.objects.get(id=assessment_id)
        
        # Get all questions for this assessment
        questions = assessment.questions.all().order_by('id')
        
        questions_data = []
        for question in questions:
            # Get test cases for this question
            test_cases = []
            try:
                for tc in TestCase.objects.filter(question=question):
                    test_cases.append({
                        'input': tc.input_data or '',
                        'expected_output': tc.output_data or '',
                        'description': tc.description or '',
                        'weightage': tc.weightage or 0
                    })
            except Exception as e:
                print(f"DEBUG: Error loading test cases for question {question.id}: {e}")
                test_cases = []
            
            # Get allowed languages
            allowed_languages = []
            if question.allowed_languages:
                try:
                    import json
                    allowed_languages = json.loads(question.allowed_languages)
                except:
                    allowed_languages = []
            
            # Get code stubs
            code_stubs = {}
            if question.code_stubs:
                try:
                    import json
                    code_stubs = json.loads(question.code_stubs)
                except:
                    code_stubs = {}
            
            questions_data.append({
                'id': question.id,
                'title': question.title,
                'description': question.description,
                'difficulty': question.difficulty,
                'points': question.points,
                'time_to_answer': question.time_to_answer,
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
            'assessment_id': assessment_id,
            'questions': questions_data,
            'questions_json': questions_json,  # JSON string for JavaScript
            'timer': assessment.timer,
            'total_questions': len(questions_data),
            'compiler_backend_url': 'http://172.23.160.1:3001'  # VM backend URL
        }
        
        print(f"DEBUG: Context created, rendering template with {len(questions_data)} questions")
        return render(request, 'coding/compiler.html', context)
        
    except Assessment.DoesNotExist:
        return JsonResponse({'error': 'Assessment not found'}, status=404)
    except Exception as e:
        print(f"DEBUG: Error loading assessment: {str(e)}")
        import traceback
        traceback.print_exc()
        return JsonResponse({'error': str(e)}, status=500)
def assessment_start_by_token(request, token):
    """
    Delegating handler that determines which app issued the invite token.
    If coming from system-setup (flow completed), start the assessment.
    If coming from start-assessment button, redirect to welcome page.
    """
    # Check if this is coming from the completed candidate flow (has referer from system-setup)
    referer = request.META.get('HTTP_REFERER', '')
    is_from_system_setup = 'system-setup' in referer
    
    # 1) Check assessment app invites (coding assessments)
    try:
        from assessment.models import CodingCandidateInvite
        try:
            invite = CodingCandidateInvite.objects.get(token=token)
            
            if is_from_system_setup:
                # User completed the flow, start the actual assessment
                return assessment_start(request, invite.assessment_id)
            else:
                # User clicked "Start Assessment" button, redirect to welcome page
                return redirect(f'/assessment/welcome/?token={token}&type=compiler')
        except CodingCandidateInvite.DoesNotExist:
            pass
    except Exception:
        # If models import fails for any reason, continue to employer flow
        pass

    # 2) Check employer_app invites
    try:
        from employer_app.models import CandidateInvite
        if CandidateInvite.objects.filter(token=token).exists():
            if is_from_system_setup:
                # User completed the flow, start the actual assessment
                from employer_app.views import start_assessment as employer_start_assessment
                return employer_start_assessment(request, token=token)
            else:
                # User clicked "Start Assessment" button, redirect to welcome page
                return redirect(f'/welcome/?token={token}&type=assessment')
    except Exception:
        # Fall through to 404 below
        pass

    # 3) Unknown token
    return JsonResponse({'error': 'Invalid or expired link'}, status=404)

def assessment_start_querytoken(request):
    token = request.GET.get('token')
    if not token:
        return JsonResponse({'error': 'Missing token'}, status=400)
    # Delegate using the same logic as the path-parameter version
    return assessment_start_by_token(request, token)


def invite_candidates(request, assessment_id):
    """
    Renders the invite candidates page for a given assessment_id.
    This allows employers to send assessment invites to candidates.
    """
    try:
        # Get the logged-in employer for security check
        user_email = request.session.get('user_email')
        employer = None
        if user_email:
            try:
                from employer_app.models import Employer
                employer = Employer.objects.get(email=user_email)
            except:
                return JsonResponse({'error': 'Authentication required'}, status=401)
        else:
            return JsonResponse({'error': 'Authentication required'}, status=401)
        
        # Get the assessment and verify ownership (only user's own assessments)
        assessment = Assessment.objects.filter(id=assessment_id, employer=employer).first()
        if not assessment:
            return JsonResponse({'error': 'Assessment not found or access denied'}, status=404)
        
        # Get all questions for this assessment
        questions = assessment.questions.all()
        
        context = {
            'assessment': assessment,
            'assessment_id': assessment_id,
            'questions': questions,
            'total_questions': questions.count(),
            'timer': assessment.timer,
        }
        
        return render(request, 'coding/CodingInviteCandidates.html', context)
        
    except Assessment.DoesNotExist:
        return JsonResponse({'error': 'Assessment not found'}, status=404)
    except Exception as e:
        print(f"DEBUG: Error loading invite page: {str(e)}")
        import traceback
        traceback.print_exc()
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def add_candidate_api(request):
    """
    Add a candidate invite using ONLY assessment app models.
    Expects JSON body: { name, email, pan_number, phone?, start_time?, end_time?, time_zone?, assessment_id? }
    If assessment_id is missing, it is inferred from Referer `/assessment/invite/<id>/`.
    Returns JSON: { success, token, start_time, end_time }.
    """
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'Method not allowed'}, status=405)

    try:
        from django.utils import timezone
        from datetime import datetime
        import uuid
        import pytz

        payload = json.loads(request.body or '{}')
        name = (payload.get('name') or '').strip()
        email = (payload.get('email') or '').strip()
        pan_number = (payload.get('pan_number') or '').strip().upper()
        phone = (payload.get('phone') or '').strip()
        start_time_str = payload.get('start_time')
        end_time_str = payload.get('end_time')
        time_zone = payload.get('time_zone') or 'UTC'

        if not (name and email and pan_number):
            return JsonResponse({'success': False, 'error': 'Missing required fields'}, status=400)

        # Assessment context: use the latest assessment the user just created via this app
        # The invite page route contains assessment_id in the URL; read it from referer when available
        assessment_id = None
        try:
            ref = request.META.get('HTTP_REFERER', '')
            # Expect .../assessment/invite/<id>/
            import re
            m = re.search(r"/assessment/invite/(\d+)/", ref)
            if m:
                assessment_id = int(m.group(1))
        except Exception:
            assessment_id = None

        if assessment_id is None:
            # Fallback: accept query ?assessment_id in URL
            try:
                assessment_id = int(request.GET.get('assessment_id'))
            except Exception:
                pass

        if assessment_id is None:
            return JsonResponse({'success': False, 'error': 'Assessment id missing'}, status=400)

        # Get the logged-in employer for security check
        user_email = request.session.get('user_email')
        employer = None
        if user_email:
            try:
                from employer_app.models import Employer
                employer = Employer.objects.get(email=user_email)
            except:
                return JsonResponse({'success': False, 'error': 'Authentication required'}, status=401)
        else:
            return JsonResponse({'success': False, 'error': 'Authentication required'}, status=401)

        # Ensure assessment exists and user has access to it (only user's own assessments)
        try:
            assessment = Assessment.objects.filter(id=assessment_id, employer=employer).first()
            if not assessment:
                return JsonResponse({'success': False, 'error': 'Assessment not found or access denied'}, status=404)
        except Assessment.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Assessment not found'}, status=404)

        # Parse optional schedule times (datetime-local strings) into UTC datetimes
        start_dt = None
        end_dt = None
        if start_time_str and end_time_str:
            try:
                tz = pytz.timezone(time_zone)
                start_dt = tz.localize(datetime.strptime(start_time_str, '%Y-%m-%dT%H:%M')).astimezone(pytz.UTC)
                end_dt = tz.localize(datetime.strptime(end_time_str, '%Y-%m-%dT%H:%M')).astimezone(pytz.UTC)
            except Exception:
                return JsonResponse({'success': False, 'error': 'Invalid date format'}, status=400)

        # Create or update local assessment CandidateInvite
        try:
            invite, created = AssessCandidateInvite.objects.get_or_create(
                assessment=assessment,
                pan_number=pan_number,
                defaults={
                    'name': name,
                    'email': email,
                    'phone': phone,
                    'start_time': start_dt,
                    'end_time': end_dt,
                    'time_zone': time_zone,
                    'token': uuid.uuid4().hex
                }
            )

            if not created:
                invite.name = name
                invite.email = email
                invite.phone = phone
                invite.start_time = start_dt
                invite.end_time = end_dt
                invite.time_zone = time_zone
                if not invite.token:
                    invite.token = uuid.uuid4().hex
                invite.save()

            start_url = request.build_absolute_uri(
                reverse('assessment:assessment_start_by_token', args=[invite.token])
            )
            return JsonResponse({
                'success': True,
                'token': invite.token,
                'start_url': start_url,
                'start_time': start_time_str,
                'end_time': end_time_str
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=500)

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)

@csrf_exempt
def send_invite_email_api(request):
    """
    Send invitations to multiple candidates.
    Accepts the payload used by CodingInviteCandidates.html:
    {
      candidates: [ { email, email_content, name, token, ... }, ... ],
      assessment_name: string,
      email_content: string // optional master template (unused if per-candidate content provided)
    }
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        from django.core.mail import EmailMultiAlternatives
        data = json.loads(request.body or '{}')
        candidates = data.get('candidates') or []
        assessment_name = data.get('assessment_name') or 'Coding Assessment'
        master_content = data.get('email_content') or ''
        if not candidates:
            return JsonResponse({'error': 'No candidates provided'}, status=400)

        subject = f"Invitation: {assessment_name}"
        sent_count = 0
        errors = []
        for c in candidates:
            to_email = (c.get('email') or '').strip()
            html = c.get('email_content') or master_content
            if not (to_email and html):
                errors.append({'email': to_email or '(missing)', 'error': 'Missing email or content'})
                continue

            # Also include a plain-text fallback
            text_alt = 'Please open this email in an HTML-compatible client to view your invite.'
            try:
                msg = EmailMultiAlternatives(subject, text_alt, None, [to_email])
                msg.attach_alternative(html, 'text/html')
                msg.send(fail_silently=False)
                sent_count += 1
            except Exception as e:
                errors.append({'email': to_email, 'error': str(e)})

        return JsonResponse({'success': True, 'sent': sent_count, 'errors': errors})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@never_cache
def compiler_proxy(request, path=''):
    """
    Proxy requests to the compiler service to avoid mixed content issues
    """
    import requests
    import json
    
    print(f"DEBUG: Proxy request received - Method: {request.method}, Path: {path}")
    print(f"DEBUG: Request headers: {dict(request.headers)}")
    print(f"DEBUG: Request body: {request.body}")
    
    # The actual compiler service URL
    compiler_base_url = 'http://localhost:3001'
    
    try:
        # Build the target URL
        if path:
            target_url = f"{compiler_base_url}/{path}"
        else:
            target_url = compiler_base_url
        
        # Add query parameters if present
        if request.GET:
            query_string = request.GET.urlencode()
            target_url += f"?{query_string}"
        
        print(f"DEBUG: Proxying request to {target_url}")
        
        # Prepare headers (exclude host and content-length)
        headers = {}
        for key, value in request.headers.items():
            if key.lower() not in ['host', 'content-length']:
                headers[key] = value
        
        # Handle OPTIONS request for CORS preflight
        if request.method == 'OPTIONS':
            django_response = HttpResponse(status=200)
            django_response['Access-Control-Allow-Origin'] = '*'
            django_response['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
            django_response['Access-Control-Allow-Headers'] = 'Content-Type, Authorization, X-Requested-With'
            django_response['Access-Control-Allow-Credentials'] = 'true'
            return django_response
        
        # Handle different HTTP methods
        if request.method == 'GET':
            response = requests.get(target_url, headers=headers, timeout=30)
        elif request.method == 'POST':
            # Get request body
            body = request.body
            if request.content_type == 'application/json':
                try:
                    body = json.dumps(json.loads(body))
                except:
                    pass
            
            response = requests.post(target_url, data=body, headers=headers, timeout=30)
        else:
            return JsonResponse({'error': f'Method {request.method} not supported'}, status=405)
        
        # Return the response
        django_response = HttpResponse(
            response.content,
            status=response.status_code,
            content_type=response.headers.get('content-type', 'application/json')
        )
        
        # Copy important headers and add CORS headers
        django_response['Access-Control-Allow-Origin'] = '*'
        django_response['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
        django_response['Access-Control-Allow-Headers'] = 'Content-Type, Authorization, X-Requested-With'
        django_response['Access-Control-Allow-Credentials'] = 'true'
        
        # Copy other important headers from the original response
        for key, value in response.headers.items():
            if key.lower() in ['content-type']:
                django_response[key] = value
        
        print(f"DEBUG: Returning response with status {response.status_code}")
        return django_response
        
    except requests.exceptions.RequestException as e:
        print(f"DEBUG: Proxy error: {str(e)}")
        return JsonResponse({'error': f'Compiler service unavailable: {str(e)}'}, status=503)
    except Exception as e:
        print(f"DEBUG: Proxy error: {str(e)}")
        return JsonResponse({'error': str(e)}, status=500)

def sample_assessment_request():
    """
    Returns a sample assessment request payload.
    """
    return {
      "timer": 1200,
      "questions": [
        {
          "title": "Reverse Words in String",
          "description": "Given a string, ...",
          "hint": "Try splitting the string.",
          "test_cases": [
            {"input_data": "abc def", "output_data": "def abc"}
          ]
        }
      ]
    }

from django.http import JsonResponse
from .models import Question
import subprocess
import os
import uuid
import tempfile
import json
import threading
import time

def get_selected_questions(request):
    """
    API endpoint to fetch questions by a list of IDs.
    Example: /api/selected_questions/?ids=1,2,3
    """
    ids = request.GET.get('ids', '')
    id_list = [int(i) for i in ids.split(',') if i.isdigit()]
    questions = Question.objects.filter(id__in=id_list)
    data = []
    for q in questions:
        data.append({
            "id": q.id,
            "title": q.title,
            "difficulty": q.difficulty,
            "time_to_answer": q.time_to_answer,
            "points": q.points,
            # Add other fields as needed
        })
    return JsonResponse({"questions": data})

# Global session storage for compiler execution
compiler_sessions = {}

# Language configuration matching the Docker compiler
LANGUAGE_CONFIG = {
    'c': {'service': 'c', 'file': 'main.c', 'command': lambda file: ['sh', '-c', f'gcc {file} -o a.out && stdbuf -i0 -o0 -e0 ./a.out']},
    'cpp': {'service': 'cpp', 'file': 'main.cpp', 'command': lambda file: ['sh', '-c', f'g++ {file} -o a.out && stdbuf -i0 -o0 -e0 ./a.out']},
    'java11': {'service': 'java', 'command': lambda file, className: ['sh', '-c', f'javac {file} && java -cp /usr/src/app {className}']},
    'java8': {'service': 'java8', 'command': lambda file, className: ['sh', '-c', f'javac {file} && java -cp /usr/src/app {className}']},
    'python3': {'service': 'python', 'file': 'main.py', 'command': lambda file: ['stdbuf', '-i0', '-o0', '-e0', 'python3', '-u', file]},
    'python27': {'service': 'python2', 'file': 'main.py', 'command': lambda file: ['stdbuf', '-i0', '-o0', '-e0', 'python', '-u', file]},
    'javascript': {'service': 'javascript', 'file': 'main.js', 'command': lambda file: ['stdbuf', '-i0', '-o0', '-e0', 'node', file]},
    'php': {'service': 'php', 'file': 'main.php', 'command': lambda file: ['stdbuf', '-i0', '-o0', '-e0', 'php', file]},
    'typescript': {'service': 'typescript', 'file': 'main.mts', 'command': lambda file: ['stdbuf', '-i0', '-o0', '-e0', 'node', '--no-warnings', '--loader', 'ts-node/esm', file]},
    'sql': {'service': 'sql', 'file': 'query.sql', 'command': lambda file: ['sh', '-c', f'sqlite3 -table -header -readonly /data/database.db < {file}']}
}

@csrf_exempt
def execute_code(request):
    """
    Execute code in Docker containers - equivalent to /execute endpoint
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    try:
        data = json.loads(request.body)
        language = data.get('language')
        code = data.get('code')
        
        if not language or not code:
            return JsonResponse({'error': 'Language and code are required'}, status=400)
        
        # SQL validation
        if language == 'sql':
            forbidden_keywords = ['INSERT', 'UPDATE', 'DELETE', 'CREATE', 'DROP', 'ALTER', 'TRUNCATE', 'GRANT', 'REVOKE']
            if any(keyword in code.upper() for keyword in forbidden_keywords):
                return JsonResponse({'error': 'Forbidden SQL keyword detected. Only SELECT statements are allowed.'}, status=403)
        
        config = LANGUAGE_CONFIG.get(language)
        if not config:
            return JsonResponse({'error': f'Unsupported language: {language}'}, status=400)
        
        session_id = str(uuid.uuid4())
        
        # Dynamic Java filename logic
        temp_file_name = config.get('file', 'main.py')
        main_class_name = 'Main'
        
        if language in ['java11', 'java8']:
            import re
            match = re.search(r'public\s+class\s+(\w+)', code)
            if match:
                main_class_name = match.group(1)
            temp_file_name = f'{main_class_name}.java'
        
        # Write the code directly into the container to avoid Windows path issues
        container_name = f"{config['service']}-compiler-container"
        container_path = f"/usr/src/app/{temp_file_name}"
        write_cmd = ['docker', 'exec', '-i', container_name, 'sh', '-c', f'cat > {container_path}']
        write_result = subprocess.run(write_cmd, input=code, text=True, capture_output=True)
        if write_result.returncode != 0:
            return JsonResponse({'error': 'Failed to prepare execution environment.', 'details': write_result.stderr}, status=500)
        
        # Execute command
        command_parts = config['command'](container_path, main_class_name)
        exec_cmd = ['docker', 'exec', '-i', container_name] + command_parts
        
        process = subprocess.Popen(
            exec_cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Create session
        session = {
            'process': process,
            'temp_file_path': None,
            'language': language,
            'output': '',
            'error': '',
            'cumulative_output': '',
            'status': 'running',
            'last_output_time': time.time(),
            'timeout_id': None
        }
        
        # Set timeout
        def timeout_handler():
            session['error'] += '\n[Execution timed out after 1 minute]\n'
            session['status'] = 'finished'
            try:
                process.kill()
            except:
                pass
        
        timeout_thread = threading.Timer(60.0, timeout_handler)
        timeout_thread.start()
        session['timeout_id'] = timeout_thread
        
        compiler_sessions[session_id] = session
        
        return JsonResponse({'sessionId': session_id})
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def cleanup_session(session_id):
    """Clean up a compiler session"""
    session = compiler_sessions.get(session_id)
    if not session:
        return
    
    if session.get('timeout_id'):
        session['timeout_id'].cancel()
    
    if session.get('process'):
        try:
            session['process'].terminate()
            session['process'].kill()
        except:
            pass
    
    if session.get('temp_file_path') and os.path.exists(session['temp_file_path']):
        try:
            os.unlink(session['temp_file_path'])
        except:
            pass
    
    if session_id in compiler_sessions:
        del compiler_sessions[session_id]

def poll_execution(request, session_id):
    """
    Poll for execution results - equivalent to /poll/:sessionId endpoint
    """
    session = compiler_sessions.get(session_id)
    
    if not session:
        return JsonResponse({'status': 'finished', 'error': 'Session not found or has expired.'}, status=404)
    
    # Read output from process
    if session['process'].poll() is None:  # Still running
        try:
            # Non-blocking read
            import select
            import sys
            
            if sys.platform != 'win32':
                # Unix-like systems
                ready, _, _ = select.select([session['process'].stdout, session['process'].stderr], [], [], 0)
                
                if session['process'].stdout in ready:
                    output = session['process'].stdout.read()
                    if output:
                        session['output'] += output
                        session['cumulative_output'] += output
                        session['last_output_time'] = time.time()
                
                if session['process'].stderr in ready:
                    error = session['process'].stderr.read()
                    if error:
                        session['error'] += error
                        session['cumulative_output'] += error
                        session['last_output_time'] = time.time()
            else:
                # Windows - simplified approach
                pass
                
        except Exception:
            pass
        
        is_still_running = True
        
        # Special handling for JavaScript/TypeScript
        if session['language'] in ['javascript', 'typescript']:
            is_idle = time.time() - session['last_output_time'] > 0.5
            if is_idle and session['cumulative_output']:
                import re
                prompt_regex = re.compile(r'(?:\?|:|%|>|\$)\s*$')
                is_waiting_for_input = prompt_regex.search(session['cumulative_output'])
                
                if not is_waiting_for_input:
                    is_still_running = False
                    session['status'] = 'finished'
                    try:
                        session['process'].kill()
                    except:
                        pass
    else:
        # Process finished
        is_still_running = False
        if session['status'] != 'finished':
            session['status'] = 'finished'
            # Read remaining output
            try:
                stdout, stderr = session['process'].communicate(timeout=1)
                if stdout:
                    session['output'] += stdout
                if stderr:
                    session['error'] += stderr
            except:
                pass
    
    response = {
        'sessionId': session_id,
        'status': session['status'],
        'output': session['output'],
        'error': session['error'],
        'isStillRunning': is_still_running
    }
    
    # Clear output for next poll
    session['output'] = ''
    session['error'] = ''
    
    # Clean up finished sessions
    if not is_still_running:
        threading.Timer(5.0, cleanup_session, args=[session_id]).start()
    
    return JsonResponse(response)

@csrf_exempt
def submit_input(request):
    """
    Submit input to running process - equivalent to /submit-input endpoint
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    try:
        data = json.loads(request.body)
        session_id = data.get('sessionId')
        input_text = data.get('input')
        
        if not session_id or input_text is None:
            return JsonResponse({'error': 'Session ID and input are required'}, status=400)
        
        session = compiler_sessions.get(session_id)
        if not session or not session.get('process') or session['process'].poll() is not None:
            return JsonResponse({'error': 'Session not found, not running, or cannot accept input.'}, status=404)
        
        try:
            session['process'].stdin.write(input_text + '\n')
            session['process'].stdin.flush()
            session['cumulative_output'] += input_text + '\n'
            session['last_output_time'] = time.time()
            return JsonResponse({'status': 'input-submitted'})
        except Exception as e:
            session['status'] = 'finished'
            return JsonResponse({'status': 'input-ignored-process-closed'})
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def get_schema(request):
    """
    Get database schema for SQL - equivalent to /schema endpoint
    """
    container_name = 'sql-compiler-container'
    # Use single-line command to avoid quoting issues inside Docker shell
    command = "sqlite3 /data/database.db -json \"SELECT m.name AS table_name, p.name AS column_name, p.type AS column_type FROM sqlite_master AS m JOIN pragma_table_info(m.name) AS p WHERE m.type = 'table' AND m.name NOT LIKE 'sqlite_%' ORDER BY m.name, p.cid;\""
    
    try:
        result = subprocess.run(
            ['docker', 'exec', container_name, 'sh', '-c', command],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode != 0:
            return JsonResponse({'error': 'Failed to fetch schema from the database.', 'details': result.stderr}, status=500)
        
        try:
            parsed_schema = json.loads(result.stdout)
            # Group the flat list of columns by table name
            grouped_schema = {}
            for item in parsed_schema:
                table_name = item['table_name']
                if table_name not in grouped_schema:
                    grouped_schema[table_name] = []
                grouped_schema[table_name].append({
                    'name': item['column_name'],
                    'type': item['column_type']
                })
            return JsonResponse(grouped_schema)
        except json.JSONDecodeError as e:
            return JsonResponse({'error': 'Failed to parse the database schema.', 'details': result.stdout}, status=500)
            
    except subprocess.TimeoutExpired:
        return JsonResponse({'error': 'Schema fetch timed out.'}, status=500)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def submit_assessment(request):
    """
    Handle assessment submission and generate PDF.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Only POST method allowed'}, status=405)
    
    try:
        import json
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.lib import colors
        from django.core.files.base import ContentFile
        from .models import Submission
        from datetime import datetime
        
        data = json.loads(request.body)
        assessment_id = data.get('assessment_id')
        candidate_email = data.get('candidate_email', 'unknown@example.com')
        submission_data = data.get('submission_data', {})
        
        if not assessment_id:
            return JsonResponse({'error': 'Assessment ID is required'}, status=400)
        
        # Get the assessment
        try:
            assessment = Assessment.objects.get(id=assessment_id)
        except Assessment.DoesNotExist:
            return JsonResponse({'error': 'Assessment not found'}, status=404)
        
        # Generate PDF
        pdf_buffer = generate_submission_pdf(submission_data, assessment)
        
        # Create submission record
        submission = Submission.objects.create(
            assessment=assessment,
            candidate_email=candidate_email,
            submission_data=submission_data
        )
        
        # Save PDF to the submission
        pdf_file = ContentFile(pdf_buffer.getvalue())
        pdf_filename = f'submission_{submission.id}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
        submission.pdf_file.save(pdf_filename, pdf_file)
        
        return JsonResponse({
            'success': True,
            'message': 'Assessment submitted successfully',
            'submission_id': submission.id
        })
        
    except Exception as e:
        return JsonResponse({'error': f'Failed to submit assessment: {str(e)}'}, status=500)

@csrf_exempt
def save_recording_api(request):
    """
    Handle recording data submission.
    """
    return JsonResponse({'success': True, 'message': 'Recording endpoint working'})

def generate_submission_pdf(submission_data, assessment):
    """
    Generate PDF with program code, language, output, and test case results.
    """
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    from io import BytesIO
    
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=1  # Center alignment
    )
    story.append(Paragraph("Assessment Submission Report", title_style))
    story.append(Spacer(1, 12))
    
    # Assessment info
    from datetime import datetime
    story.append(Paragraph(f"<b>Assessment ID:</b> {assessment.id}", styles['Normal']))
    story.append(Paragraph(f"<b>Submitted At:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
    story.append(Spacer(1, 20))
    
    # Process each question submission
    for question_id, question_data in submission_data.items():
        if not isinstance(question_data, dict):
            continue
            
        # Question header
        story.append(Paragraph(f"<b>Question {question_id}</b>", styles['Heading2']))
        story.append(Spacer(1, 10))
        
        # Language
        language = question_data.get('language', 'Not specified')
        story.append(Paragraph(f"<b>Programming Language:</b> {language}", styles['Normal']))
        story.append(Spacer(1, 10))
        
        # Code
        code = question_data.get('code', '')
        if code:
            story.append(Paragraph("<b>Submitted Code:</b>", styles['Normal']))
            # Create a table for code formatting
            code_table = Table([[code]], colWidths=[6*inch])
            code_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Courier'),
                ('FONTSIZE', (0, 0), (-1, -1), 8),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('TOPPADDING', (0, 0), (-1, -1), 12),
                ('LEFTPADDING', (0, 0), (-1, -1), 12),
                ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ]))
            story.append(code_table)
            story.append(Spacer(1, 15))
        
        # Output
        output = question_data.get('output', '')
        if output:
            story.append(Paragraph("<b>Program Output:</b>", styles['Normal']))
            output_table = Table([[output]], colWidths=[6*inch])
            output_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, -1), colors.lightblue),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Courier'),
                ('FONTSIZE', (0, 0), (-1, -1), 8),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('TOPPADDING', (0, 0), (-1, -1), 12),
                ('LEFTPADDING', (0, 0), (-1, -1), 12),
                ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ]))
            story.append(output_table)
            story.append(Spacer(1, 15))
        
        # Test case results
        test_results = question_data.get('test_results', [])
        if test_results:
            story.append(Paragraph("<b>Test Case Results:</b>", styles['Normal']))
            story.append(Spacer(1, 10))
            
            # Create table for test results
            table_data = [['Test Case', 'Input', 'Expected Output', 'Actual Output', 'Status']]
            for i, result in enumerate(test_results, 1):
                status = "PASS" if result.get('success', False) else "FAIL"
                status_color = colors.green if result.get('success', False) else colors.red
                table_data.append([
                    f"Test Case {i}",
                    str(result.get('input', '')),
                    str(result.get('expected', '')),
                    str(result.get('output', '')),
                    status
                ])
            
            test_table = Table(table_data, colWidths=[1*inch, 1.5*inch, 1.5*inch, 1.5*inch, 0.5*inch])
            test_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 8),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                # Color the status column
                ('TEXTCOLOR', (4, 1), (4, -1), colors.black),
            ]))
            story.append(test_table)
            story.append(Spacer(1, 20))
        else:
            story.append(Paragraph("<i>No test case results available</i>", styles['Normal']))
            story.append(Spacer(1, 20))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer

def thank_you(request):
    """
    Thank you page shown after assessment completion.
    """
    return render(request, 'assessment/thank_you.html')

def welcome_page(request):
    """
    Renders the welcome page for assessment candidates.
    Expects a token in the query string.
    """
    token = request.GET.get('token', '')
    flow_type = request.GET.get('type', 'compiler')  # Default to compiler for assessment app
    
    # Try to get candidate info from the token
    candidate_name = 'Candidate'
    organization_name = 'FaceDInterview'
    
    try:
        from assessment.models import CodingCandidateInvite
        invite = CodingCandidateInvite.objects.get(token=token)
        candidate_name = invite.name or 'Candidate'
        # Get organization name from assessment if available
        if invite.assessment:
            organization_name = 'FaceDInterview'
    except:
        pass
    
    context = {
        'token': token,
        'candidate_name': candidate_name,
        'organization_name': organization_name,
        'flow_type': flow_type
    }
    return render(request, 'candidate_pages/welcome.html', context)

def join_interview_page(request):
    """
    Renders the join interview page for assessment candidates.
    Expects a token in the query string.
    """
    token = request.GET.get('token', '')
    flow_type = request.GET.get('type', 'compiler')  # Default to compiler for assessment app
    
    context = {
        'token': token,
        'flow_type': flow_type
    }
    return render(request, 'candidate_pages/join-interview.html', context)

def instructions_page(request):
    """
    Renders the instructions page for assessment candidates.
    Expects a token in the query string.
    """
    token = request.GET.get('token', '')
    flow_type = request.GET.get('type', 'compiler')  # Default to compiler for assessment app
    
    context = {
        'token': token,
        'flow_type': flow_type
    }
    return render(request, 'candidate_pages/instructions.html', context)

def system_setup_page(request):
    """
    Renders the system setup page for assessment candidates.
    Expects a token in the query string.
    """
    token = request.GET.get('token', '')
    flow_type = request.GET.get('type', 'compiler')  # Default to compiler for assessment app
    
    context = {
        'token': token,
        'flow_type': flow_type
    }
    return render(request, 'candidate_pages/system-setup.html', context)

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
        data = json.loads(request.body)
        token = data.get('token', '').strip()
        email = data.get('email', '').strip().lower()
        full_name = data.get('fullName', '').strip()
        
        if not token or not email:
            return JsonResponse({'success': False, 'message': 'Token and email are required'}, status=400)
        
        # Check assessment app invites
        try:
            from assessment.models import CodingCandidateInvite
            invite = CodingCandidateInvite.objects.get(token=token)
            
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
        except CodingCandidateInvite.DoesNotExist:
            pass
        
        # Check employer app invites
        try:
            from employer_app.models import CandidateInvite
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
        
        # Check assessment app invites
        try:
            from assessment.models import CodingCandidateInvite
            invite = CodingCandidateInvite.objects.get(token=token)
            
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
        except CodingCandidateInvite.DoesNotExist:
            pass
        
        # Check employer app invites
        try:
            from employer_app.models import CandidateInvite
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


