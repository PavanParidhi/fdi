"""Check actual table names in database vs Django model expectations"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.db import connection
from employer_app.models import SupportTicket, SupportMessage, SupportUser, SupportUserRequest

print("=" * 80)
print("TABLE NAME ANALYSIS")
print("=" * 80)

with connection.cursor() as cursor:
    # Get all tables in the database
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        ORDER BY table_name;
    """)
    
    all_tables = cursor.fetchall()
    table_names = [t[0] for t in all_tables]
    
    print(f"\n[1] All tables in database ({len(table_names)}):")
    for table in table_names:
        print(f"    - {table}")
    
    # Check Django model table names
    print(f"\n[2] Django model table names:")
    print(f"    - SupportTicket: {SupportTicket._meta.db_table}")
    print(f"    - SupportMessage: {SupportMessage._meta.db_table}")
    print(f"    - SupportUser: {SupportUser._meta.db_table}")
    print(f"    - SupportUserRequest: {SupportUserRequest._meta.db_table}")
    
    # Check if Django table names exist in database
    django_tables = [
        SupportTicket._meta.db_table,
        SupportMessage._meta.db_table,
        SupportUser._meta.db_table,
        SupportUserRequest._meta.db_table
    ]
    
    print(f"\n[3] Checking if Django tables exist in database:")
    for table in django_tables:
        exists = table in table_names
        status = "[EXISTS]" if exists else "[MISSING]"
        print(f"    - {table}: {status}")
    
    # Check for any support-related tables
    support_tables = [t for t in table_names if 'support' in t.lower()]
    print(f"\n[4] Support-related tables found ({len(support_tables)}):")
    for table in support_tables:
        print(f"    - {table}")
    
    # Check for chatbot tables (old naming)
    chatbot_tables = [t for t in table_names if 'chatbot' in t.lower()]
    print(f"\n[5] Chatbot tables found ({len(chatbot_tables)}):")
    for table in chatbot_tables:
        print(f"    - {table}")

print("\n" + "=" * 80)
print("DIAGNOSIS")
print("=" * 80)

# Try to query each model
print("\n[6] Testing model queries:")
try:
    ticket_count = SupportTicket.objects.count()
    print(f"    - SupportTicket.objects.count(): {ticket_count} [OK]")
except Exception as e:
    print(f"    - SupportTicket.objects.count(): ERROR - {e}")

try:
    message_count = SupportMessage.objects.count()
    print(f"    - SupportMessage.objects.count(): {message_count} [OK]")
except Exception as e:
    print(f"    - SupportMessage.objects.count(): ERROR - {e}")

try:
    user_count = SupportUser.objects.count()
    print(f"    - SupportUser.objects.count(): {user_count} [OK]")
except Exception as e:
    print(f"    - SupportUser.objects.count(): ERROR - {e}")

try:
    request_count = SupportUserRequest.objects.count()
    print(f"    - SupportUserRequest.objects.count(): {request_count} [OK]")
except Exception as e:
    print(f"    - SupportUserRequest.objects.count(): ERROR - {e}")

print("\n" + "=" * 80)
