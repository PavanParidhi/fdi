# urls.py

from django.urls import path, re_path
from . import views # ## FIX: Use one consistent import style.
from .views import save_assessment

urlpatterns = [
    # Core & Auth URLs
    path('', views.main_page, name='main_page'),
    path('register/', views.register, name='register'),
    path('register', views.register, name='register_no_slash'),  # Handle both /register and /register/
    path('login/', views.login, name='login'), # ## NOTE: This is for user-facing login page.
    path('logout/', views.logout, name='logout'),
    path('post-logout/', views.post_logout_page, name='post_logout'),
    
    # WebSocket Health Check
    path('ws-health/', views.websocket_health_check, name='websocket_health_check'),

    ## FIX: Renamed the API-style login to avoid conflict.
   
    # OTP and Password Reset Flow
    path('verify-login-otp/', views.verify_login_otp, name='verify_login_otp'),
    path('resend-login-otp/', views.resend_login_otp, name='resend_login_otp'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('verify-reset-otp/', views.verify_reset_otp, name='verify_reset_otp'),
    path('resend-reset-otp/', views.resend_reset_otp, name='resend_reset_otp'),
    path('reset-password/', views.reset_password, name='reset_password'),

    # Main Application Pages
    path('home/', views.home, name='home'),
    path('dashboard/', views.dashboard_page, name='dashboard'), # ## FIX: More concise name
    path('liveinterview/', views.live_interview_page, name='liveinterview'), # ## FIX: More concise name
    path('managetask/', views.manage_task, name='managetask'), # ## FIX: More concise name
    path('candidate/', views.candidate_page, name='candidate'), # ## FIX: More concise name
    path('assessments/', views.get_assessments, name='get_assessments'), # ## FIX: Added name
    path('assessment-library/', views.assessment_library_page, name='assessment_library'),
    path('question-library/', views.question_library_page, name='question_library'),
    path('team-members/', views.team_members_page, name='team_members'), # ## FIX: More concise name
    path('company-profile/', views.company_profile_page, name='company_profile'), # ## FIX: More concise name
    path('setting/', views.setting_page, name='setting'), # ## FIX: More concise name

    path('candidate-assessment/', views.candidate_assessment, name='candidate_assessment'),
    # Specific Assessment Views ## FIX: Added missing names to all of these
    path('assessment-summary/', views.assessment_summary, name='assessment_summary'),
    path('assessments-page/', views.assessments_page, name='assessments_page'),
    path('api/update-assessment-completion/', views.update_assessment_completion, name='update_assessment_completion'),
    path('assessment-questions/', views.assessment_questions_view, name='assessment_questions'),
    path('java-advanced-assessment/', views.java_advanced_assessment_view, name='java_advanced_assessment'),
    path('advanced-devops-assessment/', views.advanced_devops_view, name='advanced_devops_assessment'),
    path('python-advanced-assessment/', views.python_advanced_assessment_view, name='python_advanced_assessment'),
    path('python-fundamentals-assessment/', views.python_fundamentals_assessment_view, name='python_fundamentals_assessment'),
    path('javascript-fundamentals/', views.javascript_fundamentals_view, name='javascript_fundamentals'),
    path('devops-assessment/', views.devops_assessment_view, name='devops_assessment'),
    path('cybersecurity-assessment/', views.cybersecurity_assessment_view, name='cybersecurity_assessment'),
    path('cybersecurity-advanced-assessment/', views.cybersecurity_advanced_assessment_view, name='cybersecurity_advanced_assessment'),
    path('manual-testing-assessment/', views.manual_testing_assessment_view, name='manual_testing_assessment'),
    path('advanced-manual-testing-assessment/', views.advanced_manual_testing_assessment_view, name='advanced_manual_testing_assessment'),
    path('aptitude-general-assessment/', views.aptitude_general_assessment, name='aptitude_general_assessment'),
    path('coding-assessment/', views.coding_assessment_view, name='coding_assessment'),
    ################################################################
    path('coding/test-case/', views.coding_test_case_view, name='coding_test_case'),
    path('coding/allowed-languages/', views.coding_allowed_languages_view, name='coding_allowed_languages'),
    path('coding/review-page/', views.coding_review_page_view, name='coding_review_page'),
    path('coding/preview-question/', views.coding_preview_question_view, name='coding_preview_question'),
    #################################################################

    path('coding/question-creation/', views.coding_question_creation_view, name='coding_question_creation'),
    path('coding/difficulty-levels/', views.coding_difficulty_levels_view, name='coding_difficulty_levels'),
    path('coding/library/', views.coding_library_view, name='coding_library'),
    path('api/coding/get-questions/', views.coding_get_questions_api, name='coding_get_questions_api'),
    path('assessment/manual/', views.assessment_manual_api, name='assessment_manual_api'),
    path('debug/questions/', views.debug_questions_view, name='debug_questions'),
    path('test/create-question/', views.test_create_question_view, name='test_create_question'),
    # Removed conflicting URL - assessment/api/create_assessment/ is handled by assessment app
    path('assessment/start/<int:assessment_id>/', views.assessment_start_view, name='assessment_start'),

    # Invite and Candidate Flow
    path('invite-options/', views.invite_options_page, name='invite_options_page'),
    path('invite-candidates/', views.invite_candidates_view, name='invite_candidates'),
    path('candidate-preview/', views.candidate_preview_view, name='candidate_preview'),
    path('send-invite-email/', views.send_invite_email, name='send_invite_email'),
    path('start-assessment/', views.start_assessment, name='start_assessment'),
    path('add-candidate/', views.add_candidate, name='add_candidate'),
    path('get-previous-candidates/', views.get_previous_candidates, name='get_previous_candidates'),
    path('thank-you/', views.thank_you_view, name='thank_you'),
    path('submit-feedback/', views.submit_feedback, name='submit_feedback'),
    path('candidateinformation/', views.candidateinformation_view, name='candidateinformation'),
    path('assessment-report/<int:candidate_id>/', views.assessment_report_view, name='assessment_report'),
    path('result-overview/<int:candidate_id>/', views.result_overview_view, name='result_overview'),

    # Assessment candidate pages
    path('welcome/', views.welcome_view, name='welcome'),
    path('instructions/', views.instructions_view, name='instructions'),
    path('system-setup/', views.system_setup_view, name='system_setup'),
    path('join-interview/', views.join_interview_view, name='join_interview'),
    
    # Verification API endpoints
    path('api/verify-email/', views.verify_email_api, name='verify_email_api'),
    path('api/verify-pan/', views.verify_pan_api, name='verify_pan_api'),

    # Actions and Forms
    path('interviewer/', views.interviewer_page_view, name='interviewer_interface'),
    path('automatic/', views.automatic_assessment_view, name='automatic'),
    path('delete-selected-questions/', views.delete_selected_questions, name='delete_selected_questions'),
    path('check-answers/', views.check_answers, name='check_answers'),
    path('classic-question-type/', views.classic_question_type, name='classic_question_type'),
    path('text-entry-form/', views.text_entry_form, name='text_entry_form'),
    path('true-false-form/', views.true_false_form, name='true_false_form'),
    path('text-dropdown-form/', views.text_dropdown_form, name='text_dropdown_form'),
    path('resequence-form/', views.resequence_form, name='resequence_form'),

    # Classification question pages
    path('classic_question_type/', views.classic_question_type, name='classic_question_type'),
    path('text_entry_form/', views.text_entry_form, name='text_entry_form'),
    path('true_false_form/', views.true_false_form, name='true_false_form'),
    path('text_dropdown_form/', views.text_dropdown_form, name='text_dropdown_form'),
    path('multiselectionmainpage/', views.multiselectionmainpage, name='multiselectionmainpage'),
    path('multiple_choice/', views.multiple_choice, name='multiple_choice'),
    path('essay_type_form/', views.essay_type_form, name='essay_type_form'),
    path('video_main_page/', views.video_main_page, name='video_main_page'),
    path('interviewer_review_page/', views.interviewer_review_page, name='interviewer_review_page'),
    path('audio_main_page/', views.audio_main_page, name='audio_main_page'),
    path('classification_main_page/', views.classification_main_page, name='classification_main_page'),
    path('resequence_form/', views.resequence_form, name='resequence_form'),
    path('typing/',views.typing, name='typing'),
    path('sentence_correction_form/',views.sentence_correction_form, name='sentence_correction_form'),
    path('sentence_response/', views.sentence_response, name='sentence_response'),

    # Assessment management
    path('save-assessment/', save_assessment, name='save_assessment'),
    path('assessment/<int:pk>/', views.assessment_detail, name='assessment_detail'),
    path('assessment/<int:pk>/candidate-preview/', views.manual_candidate_preview, name='manual_candidate_preview'),
    path('send-review-invite/', views.send_review_invite, name='send_review_invite'),
    path('assessment_view/', views.assessment_view, name='assessment_view'),
    path('candidate_view/',views.assessment_view, name='candidate_view'),
    path('assessments/<int:assessment_id>/delete/', views.delete_assessment, name='delete_assessment'),
    path('delete-assessment/<int:assessment_id>/', views.delete_assessment, name='delete_assessment_short'),
    path('assessments/<int:assessment_id>/restore/', views.restore_assessment, name='restore_assessment'),

    # Video Stream Detection System
    path('video_stream/', views.video_stream, name='video_stream'),
    path('get_log/', views.get_log, name='get_log'),
    path('download_log/', views.download_log, name='download_log'),
    path('get-deleted-assessments/', views.get_deleted_assessments, name='get_deleted_assessments'),
    path('api/chatbot/', views.chatbot_api, name='chatbot_api'),
    path('api/chatbot/history/', views.load_chat_history, name='load_chat_history'),
    path('api/support/connect/', views.support_connect, name='support_connect'),
    path('api/support/tickets/<str:ticket_id>/messages/', views.support_ticket_messages, name='support_ticket_messages'),
    path('api/debug/live-chat/', views.debug_live_chat, name='debug_live_chat'),
    path('interview-terminated/', views.interview_terminated_view, name='interview_terminated'),
    path('update-interview-status/', views.update_interview_status, name='update_interview_status'),
    path('submit-interview-feedback/', views.submit_interview_feedback, name='submit_interview_feedback'),
    # Support team pages
    path('support/login/', views.support_login, name='support_login'),
    path('support/logout/', views.support_logout, name='support_logout'),
    path('support/tickets/', views.support_tickets, name='support_tickets'),
    path('support/tickets/assign/<str:ticket_id>/', views.support_assign_ticket, name='support_assign_ticket'),
    path('support/tickets/resolve/<str:ticket_id>/', views.support_resolve_ticket, name='support_resolve_ticket'),
    path('support/requests/approve/<int:request_id>/', views.support_approve_request, name='support_approve_request'),
    path('support/requests/reject/<int:request_id>/', views.support_reject_request, name='support_reject_request'),
    path('api/support/pending-requests/', views.support_pending_requests, name='support_pending_requests'),
    path('api/support/approved-users/', views.support_approved_users, name='support_approved_users'),
    path('api/support/tickets-list/', views.support_tickets_api, name='support_tickets_api'),
    path('support/users/delete/<int:user_id>/', views.support_delete_user, name='support_delete_user'),
    
    # Agent Activity and Status Management
    path('api/support/agent-status/', views.support_agent_status, name='support_agent_status'),
    path('api/support/agents-list/', views.support_agents_list, name='support_agents_list'),
    path('api/support/update-activity/', views.support_update_activity, name='support_update_activity'),
    path('api/support/assign-ticket-with-status/<str:ticket_id>/', views.support_assign_ticket_with_status, name='support_assign_ticket_with_status'),
    # Assessment termination
    path('terminate-assessment/', views.terminate_assessment, name='terminate_assessment'),
    

    
    path('add-interview-candidate/', views.add_interview_candidate, name='add_interview_candidate'),
    path('send-interview-invite/', views.send_interview_invite, name='send_interview_invite'),
    path('start-interview/', views.start_interview, name='start_interview'),
    path('live-interview/', views.live_interview_page_view, name='live_interview_page_view'),
    path('candidate-interview/', views.candidate_interview_page, name='candidate_interview_page'),

    # Feedback Page
    path('feedback-page/', views.feedback_page_view, name='feedback_page'),

    # Candidate management (Live Interviews)
    path('delete-candidates/', views.delete_candidates, name='delete_candidates'),

    # Submit Interview Feedback
    path('submit-interview-feedback/', views.submit_interview_feedback, name='submit_interview_feedback'),

    # Get Interview Feedback
    path('get-interview-feedback/', views.get_interview_feedback, name='get_interview_feedback'),

    # Add this URL pattern for viewing feedback
    path('view-feedback/<int:candidate_id>/', views.view_feedback, name='view_feedback'),

]