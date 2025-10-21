"""
Quick script to help clear support-related session variables for testing.
Run this if your regular user messages are showing up as 'agent' messages.

Usage:
    python clear_support_session.py
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.contrib.sessions.models import Session
from django.contrib.sessions.backends.db import SessionStore
from django.utils import timezone

print("Support Session Cleaner")
print("=" * 60)

# Find all active sessions
active_sessions = Session.objects.filter(expire_date__gte=timezone.now())
print(f"Found {active_sessions.count()} active sessions")

cleaned_count = 0
for session in active_sessions:
    data = session.get_decoded()
    
    # Check if this session has support-related keys
    has_support_keys = any(key in data for key in ['support_user', 'support_user_role', 'support_user_id'])
    
    if has_support_keys:
        print(f"\nSession: {session.session_key[:16]}...")
        print(f"  - support_user: {data.get('support_user', 'N/A')}")
        print(f"  - support_user_role: {data.get('support_user_role', 'N/A')}")
        print(f"  - user_email: {data.get('user_email', 'N/A')}")
        
        # Delete support keys but keep the session
        # (This is safer as it preserves the user's regular login)
        store = SessionStore(session_key=session.session_key)
        
        if 'support_user' in store:
            del store['support_user']
        if 'support_user_role' in store:
            del store['support_user_role']
        if 'support_user_id' in store:
            del store['support_user_id']
        
        store.save()
        cleaned_count += 1
        print(f"  [OK] Cleaned support keys from this session")

print(f"\n[SUCCESS] Done! Cleaned {cleaned_count} sessions.")
print("\n[TIP] If you still see issues, try:")
print("   1. Clear your browser cookies")
print("   2. Log out and log back in")
print("   3. Use Incognito/Private browsing mode for testing")

