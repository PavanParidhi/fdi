from django.utils import timezone
from django.http import JsonResponse
from django.contrib import messages
from .models import SupportUser
import json


class AgentActivityMiddleware:
    """
    Middleware to track agent activity and handle auto-logout
    - Tracks last activity timestamp
    - Handles 6-hour inactivity auto-logout
    - Handles 24-hour absolute auto-logout
    - Updates agent online status
    """
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Process request before view
        self.process_request(request)
        
        response = self.get_response(request)
        
        # Process response after view
        self.process_response(request, response)
        
        return response

    def process_request(self, request):
        """Process request to check agent session validity"""
        # Only process support-related requests
        if not request.path.startswith('/support/'):
            return
        
        # Check if user is logged in as agent/head
        support_user_id = request.session.get('support_user_id')
        if not support_user_id:
            return
        
        try:
            support_user = SupportUser.objects.get(id=support_user_id)
            
            # Check if session should be auto-logged out
            should_logout, reason = support_user.should_auto_logout()
            if should_logout:
                # Clear session
                request.session.flush()
                messages.warning(request, f'Session expired: {reason}')
                return
            
            # Update last activity
            support_user.last_activity = timezone.now()
            support_user.is_online = True
            support_user.save(update_fields=['last_activity', 'is_online'])
            
        except SupportUser.DoesNotExist:
            # Clear invalid session
            request.session.flush()
            return

    def process_response(self, request, response):
        """Process response to update activity for message-related requests"""
        # Only process support-related requests
        if not request.path.startswith('/support/'):
            return response
        
        # Check if user is logged in as agent/head
        support_user_id = request.session.get('support_user_id')
        if not support_user_id:
            return response
        
        # Update message activity for chat-related requests
        if any(path in request.path for path in ['/messages/', '/chat/', '/ticket/']):
            try:
                support_user = SupportUser.objects.get(id=support_user_id)
                support_user.last_message_time = timezone.now()
                support_user.save(update_fields=['last_message_time'])
            except SupportUser.DoesNotExist:
                pass
        
        return response


class AgentSessionManager:
    """Utility class for managing agent sessions"""
    
    @staticmethod
    def login_agent(agent, request):
        """Set up session for logged-in agent"""
        from datetime import timedelta
        
        # Set session variables
        request.session['support_user_id'] = agent.id
        request.session['support_user'] = agent.name
        request.session['support_user_role'] = agent.role
        
        # Set session expiry (24 hours from now)
        agent.session_expiry = timezone.now() + timedelta(hours=24)
        agent.last_login = timezone.now()
        agent.last_activity = timezone.now()
        agent.is_online = True
        agent.save(update_fields=['session_expiry', 'last_login', 'last_activity', 'is_online'])
    
    @staticmethod
    def logout_agent(agent):
        """Logout agent and clear session data"""
        agent.is_online = False
        agent.session_expiry = None
        agent.save(update_fields=['is_online', 'session_expiry'])
    
    @staticmethod
    def get_online_agents():
        """Get all online agents"""
        return SupportUser.objects.filter(
            is_online=True,
            is_active=True,
            role__in=['agent', 'head']
        ).order_by('name')
    
    @staticmethod
    def get_agent_status(agent):
        """Get agent status information"""
        # If agent has never logged in (last_login is null), show as offline
        if not agent.last_login:
            return {
                'status': 'offline',
                'color': 'gray',
                'can_assign': False,
                'last_activity': agent.last_activity
            }
        
        # If agent has logged in but doesn't have new session system fields, show as available
        if agent.last_login and not agent.session_expiry:
            return {
                'status': 'available',
                'color': 'blue',
                'can_assign': True,
                'last_activity': agent.last_activity
            }
        
        # If agent has session_expiry but is not online, check if session is still valid
        if agent.session_expiry and not agent.is_online:
            from django.utils import timezone
            if timezone.now() < agent.session_expiry:
                # Session is still valid, show as available
                return {
                    'status': 'available',
                    'color': 'blue',
                    'can_assign': True,
                    'last_activity': agent.last_activity
                }
            else:
                # Session expired, show as offline
                return {
                    'status': 'offline',
                    'color': 'gray',
                    'can_assign': False,
                    'last_activity': agent.last_activity
                }
        
        # If agent is not online, show as offline
        if not agent.is_online:
            return {
                'status': 'offline',
                'color': 'gray',
                'can_assign': False,
                'last_activity': agent.last_activity
            }
        
        # Check if session is valid
        if not agent.is_session_valid():
            agent.is_online = False
            agent.save(update_fields=['is_online'])
            return {
                'status': 'offline',
                'color': 'gray',
                'can_assign': False,
                'last_activity': agent.last_activity
            }
        
        # Check for warning time
        warning_time = agent.get_session_warning_time()
        if warning_time is not None:
            return {
                'status': 'warning',
                'color': 'orange',
                'can_assign': True,
                'warning_time': warning_time,
                'last_activity': agent.last_activity
            }
        
        return {
            'status': 'online',
            'color': 'green',
            'can_assign': True,
            'last_activity': agent.last_activity
        }
