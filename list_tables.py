"""Show all tables in the database"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.db import connection

print("=" * 70)
print("TABLES IN YOUR DATABASE")
print("=" * 70)

with connection.cursor() as cursor:
    # List all tables in public schema
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        ORDER BY table_name;
    """)
    
    all_tables = cursor.fetchall()
    
    employer_tables = [t[0] for t in all_tables if t[0].startswith('employer_app_')]
    chatbot_tables = [t[0] for t in all_tables if t[0].startswith('chatbot_')]
    other_tables = [t[0] for t in all_tables if not t[0].startswith('employer_app_') and not t[0].startswith('chatbot_')]
    
    print(f"\n[ACTIVE] Django 'employer_app' tables ({len(employer_tables)}):")
    for table in employer_tables[:10]:  # Show first 10
        print(f"  - {table}")
    if len(employer_tables) > 10:
        print(f"  ... and {len(employer_tables) - 10} more")
    
    if chatbot_tables:
        print(f"\n[OLD/UNUSED] 'chatbot' tables ({len(chatbot_tables)}):")
        for table in chatbot_tables[:10]:
            print(f"  - {table}")
        if len(chatbot_tables) > 10:
            print(f"  ... and {len(chatbot_tables) - 10} more")
        print("\n  Note: These are old tables, not used by current app!")
    
    if other_tables:
        print(f"\n[SYSTEM] Other tables ({len(other_tables)}):")
        for table in other_tables[:5]:
            print(f"  - {table}")

print("\n" + "=" * 70)
print("SUPPORT TICKET TABLES (use these in pgAdmin):")
print("=" * 70)
print("  - employer_app_supportticket")
print("  - employer_app_supportmessage")
print("  - employer_app_supportuser")
print("  - employer_app_supportuserrequest")
print("\nUse these table names in your queries, NOT the chatbot_ ones!")
print("=" * 70)

