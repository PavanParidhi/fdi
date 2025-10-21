# assessment/urls.py

from django.urls import path
from . import views

app_name = 'assessment'

urlpatterns = [
    # The home page where the user chooses Manual or Automatic
    path('', views.assessment_home, name='assessment_home'),
    
    # Page to choose difficulty
    path('difficulty/', views.difficulty_choice, name='difficulty_choice'),

    # The page for manually creating a question
    path('manual/', views.manual_question_create, name='manual_question'),
    
    # The page that displays the question library
    path('library/', views.question_library, name='question_library'),

    # The page to review selected questions
    path('review/', views.review_selection, name='review_selection'),
    
    # The API endpoint that provides question data as JSON
    path('api/questions/', views.get_questions_api, name='get_questions_api'),

    # API endpoint to list assessments for the logged-in employer
    path('api/assessments/', views.list_assessments_api, name='list_assessments_api'),

    # API endpoint to create an assessment
    path('api/create_assessment/', views.create_assessment, name='create_assessment'),

    # API endpoint to get assessment by ID
    path('api/assessment/<int:assessment_id>/', views.get_assessment, name='get_assessment'),

    # API endpoint to list candidate invites for a specific assessment
    path('api/assessment/<int:assessment_id>/invites/', views.list_candidate_invites_api, name='list_candidate_invites_api'),

    # API endpoint to list submissions for a specific assessment
    path('api/assessment/<int:assessment_id>/submissions/', views.list_assessment_submissions_api, name='list_assessment_submissions_api'),

    # The page to start the assessment (served under /assessment/start/<id>/)
    path('start/<int:assessment_id>/', views.assessment_start, name='assessment_start'),
    # Token-based start link for candidates
    path('start-token/<str:token>/', views.assessment_start_by_token, name='assessment_start_by_token'),
    # Backwards-compat: accept /start-assessment/?token=...
    path('start-assessment/', views.assessment_start_querytoken, name='assessment_start_querytoken'),

    # The page to invite candidates to an assessment
    path('invite/<int:assessment_id>/', views.invite_candidates, name='invite_candidates'),

    # API endpoint to get selected questions
    path('api/selected_questions/', views.get_selected_questions, name='get_selected_questions'),
    
    # Compiler API endpoints
    path('api/execute/', views.execute_code, name='execute_code'),
    path('api/poll/<str:session_id>/', views.poll_execution, name='poll_execution'),
    path('api/submit-input/', views.submit_input, name='submit_input'),
    
    # Candidate invite API endpoints
    path('api/add-candidate/', views.add_candidate_api, name='add_candidate_api'),
    path('api/send-invite-email/', views.send_invite_email_api, name='send_invite_email_api'),
    path('api/schema/', views.get_schema, name='get_schema'),
    
    # Submission endpoint
    path('api/submit/', views.submit_assessment, name='submit_assessment'),
    
    # Recording endpoint
    path('api/save-recording/', views.save_recording_api, name='save_recording'),
    
    # Thank you page
    path('thank-you/', views.thank_you, name='thank_you'),
    
    # Candidate flow pages for assessment app
    path('welcome/', views.welcome_page, name='welcome'),
    path('join-interview/', views.join_interview_page, name='join_interview'),
    path('instructions/', views.instructions_page, name='instructions'),
    path('system-setup/', views.system_setup_page, name='system_setup'),
    
    # Verification API endpoints
    path('api/verify-email/', views.verify_email_api, name='verify_email_api'),
    path('api/verify-pan/', views.verify_pan_api, name='verify_pan_api'),

    # Compiler proxy for HTTPS sites (avoid mixed content)
    # Accept both with and without trailing slashes to prevent POST redirects (403)
    path('compiler-proxy/', views.compiler_proxy, name='compiler_proxy'),
    path('compiler-proxy', views.compiler_proxy, name='compiler_proxy_no_slash'),
    path('compiler-proxy/<path:path>/', views.compiler_proxy, name='compiler_proxy_path'),
    path('compiler-proxy/<path:path>', views.compiler_proxy, name='compiler_proxy_path_no_slash'),
]
