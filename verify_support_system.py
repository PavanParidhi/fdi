"""
Quick verification script to check if the support system is working correctly.
Run this after fixes to ensure everything is operational.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from employer_app.models import SupportTicket, SupportMessage, SupportUser
from django.db import connection

print("=" * 70)
print("SUPPORT SYSTEM VERIFICATION")
print("=" * 70)

# Check 1: Database Schema
print("\n[1] Checking database schema...")
with connection.cursor() as cursor:
    cursor.execute("""
        SELECT column_name 
        FROM information_schema.columns 
        WHERE table_name='employer_app_supportticket' 
        AND column_name='company';
    """)
    result = cursor.fetchone()
    
    if result:
        print("    [OK] Column 'company' exists in database")
    else:
        print("    [FAIL] Column 'company' missing!")

# Check 2: Can Query Tickets
print("\n[2] Checking ticket queries...")
try:
    ticket_count = SupportTicket.objects.count()
    print(f"    [OK] Found {ticket_count} tickets in database")
    
    if ticket_count > 0:
        latest = SupportTicket.objects.order_by('-created_at').first()
        print(f"    [OK] Latest ticket: #{latest.id} ({latest.status})")
except Exception as e:
    print(f"    [FAIL] Error querying tickets: {e}")

# Check 3: Can Query Messages
print("\n[3] Checking message queries...")
try:
    message_count = SupportMessage.objects.count()
    print(f"    [OK] Found {message_count} messages in database")
    
    if message_count > 0:
        # Check role distribution
        user_msgs = SupportMessage.objects.filter(role='user').count()
        agent_msgs = SupportMessage.objects.filter(role='agent').count()
        print(f"    [INFO] User messages: {user_msgs}, Agent messages: {agent_msgs}")
except Exception as e:
    print(f"    [FAIL] Error querying messages: {e}")

# Check 4: Support Users
print("\n[4] Checking support users...")
try:
    support_count = SupportUser.objects.filter(is_approved=True).count()
    print(f"    [OK] Found {support_count} approved support users")
    
    if support_count > 0:
        heads = SupportUser.objects.filter(role='head', is_approved=True).count()
        agents = SupportUser.objects.filter(role='agent', is_approved=True).count()
        print(f"    [INFO] Heads: {heads}, Agents: {agents}")
except Exception as e:
    print(f"    [FAIL] Error querying support users: {e}")

# Check 5: API Endpoints (just verify they're defined)
print("\n[5] Checking API endpoints...")
try:
    from django.urls import reverse
    endpoints = [
        'support_connect',
        'support_ticket_messages',
    ]
    all_ok = True
    for endpoint in endpoints:
        try:
            url = reverse(endpoint, kwargs={'ticket_id': '000001'}) if 'messages' in endpoint else reverse(endpoint)
            print(f"    [OK] Endpoint '{endpoint}' is defined: {url}")
        except Exception as e:
            print(f"    [FAIL] Endpoint '{endpoint}' not found: {e}")
            all_ok = False
    
    if all_ok:
        print("    [OK] All API endpoints are defined")
except Exception as e:
    print(f"    [FAIL] Error checking endpoints: {e}")

# Summary
print("\n" + "=" * 70)
print("VERIFICATION SUMMARY")
print("=" * 70)
print("\nIf all checks show [OK], the support system is working correctly.")
print("\nNext steps:")
print("  1. Visit http://localhost:8000/support/")
print("  2. Log in with support credentials")
print("  3. Click 'Chat' on any ticket")
print("  4. Verify chat opens and displays messages")
print("\nIf chat still doesn't work, check browser console (F12) for errors.")
print("=" * 70)

