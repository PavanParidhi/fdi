# Agent Auto-Logout System Implementation

## Overview
This document describes the implementation of a comprehensive agent auto-logout system for the support ticket management system. The system includes real-time activity tracking, automatic logout based on inactivity, warning notifications, and enhanced ticket assignment with agent status indicators.

## Features Implemented

### 1. Database Schema Updates
- **New Fields Added to SupportUser Model:**
  - `last_activity`: Tracks the last time an agent was active
  - `session_expiry`: Sets 24-hour session expiration time
  - `is_online`: Boolean flag indicating if agent is currently online
  - `last_message_time`: Tracks the last time agent sent/received a message

### 2. Session Management System
- **AgentSessionManager Class** (`employer_app/agent_activity_middleware.py`):
  - `login_agent()`: Sets up session with 24-hour expiry
  - `logout_agent()`: Clears session and sets offline status
  - `get_online_agents()`: Returns list of currently online agents
  - `get_agent_status()`: Returns detailed status information

### 3. Auto-Logout Logic
- **24-Hour Absolute Logout**: Agents are automatically logged out after 24 hours regardless of activity
- **6-Hour Inactivity Logout**: Agents are logged out after 6 hours of no message activity
- **5-Minute Warning**: Agents receive a warning notification 5 minutes before auto-logout

### 4. Middleware Integration
- **AgentActivityMiddleware**: Automatically tracks agent activity and handles auto-logout
- Updates `last_activity` timestamp on every request
- Updates `last_message_time` for chat-related requests
- Automatically logs out agents when conditions are met

### 5. API Endpoints
- **`/api/support/agent-status/`**: Get current agent's status information
- **`/api/support/agents-list/`**: Get list of all agents with their status
- **`/api/support/update-activity/`**: Update agent activity timestamp
- **`/api/support/assign-ticket-with-status/`**: Enhanced ticket assignment with status checking

### 6. Enhanced UI Features

#### Agent Status Indicators
- **Green (Online)**: Agent is online and can be assigned tickets
- **Orange (Warning)**: Agent is online but will be logged out soon
- **Gray (Offline)**: Agent is offline and cannot be assigned tickets

#### Ticket Assignment Modal
- Real-time agent list with status indicators
- Color-coded status badges
- Warning countdown timers
- Disabled assignment for offline agents
- Visual feedback for agent selection

#### Real-Time Notifications
- Auto-logout warning modal with countdown
- Session expired notifications
- Activity tracking feedback
- Success/error messages for actions

### 7. JavaScript Activity Tracking
- **Real-time monitoring**: Tracks mouse, keyboard, and touch events
- **Periodic updates**: Updates activity every 30 seconds
- **Warning checks**: Checks for warnings every 10 seconds
- **Debounced updates**: Prevents excessive API calls
- **Automatic cleanup**: Stops tracking on page unload

## Technical Implementation Details

### Model Methods
```python
def is_session_valid(self):
    """Check if agent session is still valid"""
    
def should_auto_logout(self):
    """Check if agent should be auto-logged out"""
    
def get_session_warning_time(self):
    """Get time remaining before auto-logout warning"""
```

### Middleware Configuration
The middleware is added to `MIDDLEWARE` in `settings.py`:
```python
MIDDLEWARE = [
    # ... other middleware
    'employer_app.agent_activity_middleware.AgentActivityMiddleware',
    # ... other middleware
]
```

### URL Patterns
New URL patterns added to `employer_app/urls.py`:
```python
path('api/support/agent-status/', views.support_agent_status, name='support_agent_status'),
path('api/support/agents-list/', views.support_agents_list, name='support_agents_list'),
path('api/support/update-activity/', views.support_update_activity, name='support_update_activity'),
path('api/support/assign-ticket-with-status/<str:ticket_id>/', views.support_assign_ticket_with_status, name='support_assign_ticket_with_status'),
```

## Usage Instructions

### For Administrators (Head Role)
1. **View Agent Status**: All agents are displayed with their current status
2. **Assign Tickets**: Only online agents can be assigned tickets
3. **Monitor Activity**: Real-time status updates show agent availability

### For Agents
1. **Automatic Tracking**: Activity is tracked automatically
2. **Warning Notifications**: Receive 5-minute warnings before logout
3. **Session Extension**: Click "Stay Logged In" to extend session
4. **Manual Logout**: Can logout manually at any time

### For System Administrators
1. **Database Migration**: Run `python manage.py migrate` to apply schema changes
2. **Middleware**: Ensure middleware is properly configured
3. **Monitoring**: Check agent status through admin interface

## Security Features

### Session Security
- 24-hour maximum session duration
- Automatic logout on inactivity
- Secure session management
- CSRF protection on all endpoints

### Activity Validation
- Server-side validation of agent status
- Prevention of ticket assignment to offline agents
- Real-time status verification

## Performance Considerations

### Optimized Queries
- Efficient database queries for agent status
- Minimal overhead for activity tracking
- Debounced JavaScript updates

### Caching
- Session data cached in Django sessions
- Minimal database hits for status checks
- Efficient middleware processing

## Error Handling

### Graceful Degradation
- System continues to work if activity tracking fails
- Fallback to basic assignment if status check fails
- User-friendly error messages

### Logging
- Activity tracking errors logged to console
- Session management errors handled gracefully
- Debug information available for troubleshooting

## Future Enhancements

### Potential Improvements
1. **Configurable Timeouts**: Make logout times configurable per agent
2. **Activity Reports**: Generate reports on agent activity
3. **Team Notifications**: Notify team when agents go offline
4. **Mobile Support**: Enhanced mobile activity tracking
5. **Integration**: Integration with external monitoring systems

## Testing

### Manual Testing
1. Login as an agent
2. Wait for activity tracking to start
3. Test warning notifications
4. Test auto-logout functionality
5. Test ticket assignment with different agent statuses

### Automated Testing
- Unit tests for model methods
- Integration tests for API endpoints
- Middleware testing
- JavaScript functionality testing

## Troubleshooting

### Common Issues
1. **Agents not showing as online**: Check middleware configuration
2. **Warnings not appearing**: Verify JavaScript is enabled
3. **Assignment failing**: Check agent status and permissions
4. **Session not expiring**: Verify database migration applied

### Debug Steps
1. Check browser console for JavaScript errors
2. Verify API endpoints are accessible
3. Check database for proper field values
4. Test middleware functionality

## Conclusion

The Agent Auto-Logout System provides a comprehensive solution for managing agent sessions and ensuring optimal ticket assignment. The system is designed to be user-friendly, secure, and performant while providing real-time feedback and automatic session management.

The implementation includes:
- ✅ Database schema updates
- ✅ Middleware for activity tracking
- ✅ API endpoints for status management
- ✅ Enhanced UI with color-coded status indicators
- ✅ Real-time JavaScript tracking and notifications
- ✅ Automatic logout based on inactivity and time limits
- ✅ 5-minute warning system
- ✅ Secure session management

All requirements have been successfully implemented and the system is ready for production use.
