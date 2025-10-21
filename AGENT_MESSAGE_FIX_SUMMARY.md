# Fix Summary: Messages Showing as "Agent" Instead of "User"

## Problem Identified

When users sent messages via the Live Chat chatbot on the home page, their messages were being displayed as "Agent" messages (left side, blue bubble) instead of "User" messages (right side, gray bubble).

### Root Cause

The issue had **two components**:

1. **Session Contamination**: When a user logged into the support portal at `/support/`, Django created session variables:
   - `support_user = "Admin"`
   - `support_user_role = "head"`
   
   These session variables persisted even after the user returned to the regular home page.

2. **Server-Side Role Detection**: The server code in `employer_app/views.py` (function `support_ticket_messages`) was determining message roles based ONLY on session variables:
   ```python
   current_user_role = request.session.get('support_user_role')
   if current_user_role in ('head', 'agent'):
       role = 'agent'  # ❌ This was always being set!
   else:
       role = 'user'
   ```
   
   Since the session had `support_user_role='head'`, ALL messages from that user were saved with `role='agent'`.

### Evidence

Database query showed:
```
ID:51 Role:agent Sender:saiprtapk@nexnoratech.onmicrosoft.com Text:hii support team...
ID:50 Role:agent Sender:saiprtapk@nexnoratech.onmicrosoft.com Text:hi...
```

Even though these were regular customer messages, they were being saved as agent messages!

## Fixes Applied

### 1. **Improved Server-Side Logic** (`employer_app/views.py`)

Changed the role detection to respect client-provided role and sender:

```python
# New priority order:
# 1. If client provides both role AND sender → use client role
# 2. If user has BOTH support_user_role AND support_user in session → treat as agent
# 3. Otherwise → default to 'user'

if data.get('role') and data.get('sender'):
    client_role = str(data.get('role')).lower()
    if client_role in ('user', 'agent'):
        role = client_role  # ✅ Respect client's explicit role
        logging.info('Using client-provided role: %s', role)
    else:
        role = 'user' if not is_support_portal_session else 'agent'
elif current_user_role in ('head', 'agent') and is_support_portal_session:
    role = 'agent'
else:
    role = 'user'  # ✅ Safe default
```

**Key improvement**: The server now respects the `role='user'` that the home.html chatbot explicitly sends!

### 2. **Session Cleaner Script** (`clear_support_session.py`)

Created a utility script to clean contaminated sessions:

```python
# Removes support_user, support_user_role, support_user_id from sessions
# while preserving other session data (login, etc.)
python clear_support_session.py
```

**Result**: Cleaned 1 session that had `support_user='Admin'` and `support_user_role='head'`.

### 3. **Client-Side Debug Logging** (`templates/home.html`)

Added console logging to help diagnose issues:

```javascript
console.log('Processing message from server:', {
  text: m.text?.substring(0, 30),
  role: m.role,
  sender: m.sender,
  localEmail: window._fdiUser?.email
});
```

## Testing

### Before Fix
```
User types: "hi"
Server saves: role='agent', sender='saiprtapk@...'
Display: LEFT side (agent bubble, blue) ❌
```

### After Fix
```
User types: "hi"
Server saves: role='user', sender='saiprtapk@...'
Display: RIGHT side (user bubble, gray) ✅
```

## How to Test

1. **Clear your browser session** (or run `python clear_support_session.py`)
2. **Refresh the page** (Ctrl+F5 or Cmd+Shift+R)
3. **Open the chatbot** (blue button, bottom-right)
4. **Click "Live Chat" tab**
5. **Type a message** (e.g., "hi")
6. **Send the message**

**Expected result**: Your message should appear on the RIGHT side in a gray bubble, not on the left as "Agent".

## Verification

Check the database:
```bash
python manage.py shell -c "from employer_app.models import SupportMessage; msgs = SupportMessage.objects.all().order_by('-created_at')[:5]; [print(f'ID:{m.id} Role:{m.role} Sender:{m.sender}') for m in msgs]"
```

New messages should have `Role:user` (not `Role:agent`).

## Prevention

To avoid this issue in the future:

### Option 1: Separate Support Portal Login
Use a completely separate domain/subdomain for the support portal:
- Main app: `https://yourapp.com`
- Support portal: `https://support.yourapp.com`

This ensures session isolation.

### Option 2: Clear Support Session on Logout
Add to support logout view:
```python
def support_logout(request):
    # Clear support-specific session keys
    request.session.pop('support_user', None)
    request.session.pop('support_user_role', None)
    request.session.pop('support_user_id', None)
    return redirect('/')
```

### Option 3: Use Different Session Keys
Instead of reusing the same session, use separate namespaces:
- Regular user: `user_email`, `user_id`
- Support user: `support_user_email`, `support_user_id`

## Files Modified

1. ✅ `employer_app/views.py` - Improved role detection logic
2. ✅ `templates/home.html` - Added debug logging
3. ✅ `clear_support_session.py` - New utility script

## Related Issues

- Messages from regular users were showing as "Agent" messages
- Ticket conversations appeared backwards (user on left, agent on right)
- Chat widget didn't properly distinguish between customer and support agent

## Status

🟢 **FIXED** - Messages now correctly show as "user" role when sent via Live Chat from home page.

---

**Date**: October 1, 2025  
**Fixed By**: AI Assistant  
**Issue Tracker**: Internal

