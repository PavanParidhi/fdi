"""Comprehensive database storage check"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.db import connection
from employer_app.models import SupportTicket, SupportMessage, SupportUser, SupportUserRequest
from django.contrib.sessions.models import Session

print("=" * 80)
print("COMPREHENSIVE DATABASE STORAGE CHECK")
print("=" * 80)

# 1. Check database connection and basic info
print("\n[1] DATABASE CONNECTION INFO")
print("-" * 40)
with connection.cursor() as cursor:
    cursor.execute("SELECT current_database(), current_user, version();")
    db_info = cursor.fetchone()
    print(f"Database: {db_info[0]}")
    print(f"User: {db_info[1]}")
    print(f"PostgreSQL Version: {db_info[2].split(',')[0]}")

# 2. Check if tables exist and have data
print("\n[2] TABLE EXISTENCE AND DATA COUNTS")
print("-" * 40)
with connection.cursor() as cursor:
    # Check all employer_app tables
    cursor.execute("""
        SELECT table_name, 
               (SELECT COUNT(*) FROM information_schema.columns 
                WHERE table_name = t.table_name AND table_schema = 'public') as column_count
        FROM information_schema.tables t
        WHERE table_schema = 'public' 
        AND table_name LIKE 'employer_app_%'
        ORDER BY table_name;
    """)
    
    tables = cursor.fetchall()
    print(f"Found {len(tables)} employer_app tables:")
    
    for table_name, col_count in tables:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {table_name};")
            row_count = cursor.fetchone()[0]
            print(f"  [OK] {table_name}: {row_count} rows, {col_count} columns")
        except Exception as e:
            print(f"  [ERROR] {table_name}: ERROR - {e}")

# 3. Test Django ORM queries
print("\n[3] DJANGO ORM QUERY TESTS")
print("-" * 40)
try:
    ticket_count = SupportTicket.objects.count()
    print(f"SupportTicket.objects.count(): {ticket_count}")
    
    if ticket_count > 0:
        # Show sample tickets
        sample_tickets = SupportTicket.objects.all()[:3]
        print("Sample tickets:")
        for ticket in sample_tickets:
            print(f"  - ID: {ticket.id}, Sender: {ticket.sender}, Status: {ticket.status}")
except Exception as e:
    print(f"SupportTicket ERROR: {e}")

try:
    message_count = SupportMessage.objects.count()
    print(f"SupportMessage.objects.count(): {message_count}")
except Exception as e:
    print(f"SupportMessage ERROR: {e}")

try:
    user_count = SupportUser.objects.count()
    print(f"SupportUser.objects.count(): {user_count}")
except Exception as e:
    print(f"SupportUser ERROR: {e}")

# 4. Check database file size and location
print("\n[4] DATABASE STORAGE INFO")
print("-" * 40)
with connection.cursor() as cursor:
    # Get database size
    cursor.execute("SELECT pg_size_pretty(pg_database_size(current_database()));")
    db_size = cursor.fetchone()[0]
    print(f"Database size: {db_size}")
    
    # Get table sizes
    cursor.execute("""
        SELECT 
            schemaname,
            tablename,
            pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
        FROM pg_tables 
        WHERE schemaname = 'public' 
        AND tablename LIKE 'employer_app_%'
        ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
    """)
    
    table_sizes = cursor.fetchall()
    print(f"\nTable sizes:")
    for schema, table, size in table_sizes:
        print(f"  - {table}: {size}")

# 5. Check for any data corruption or issues
print("\n[5] DATA INTEGRITY CHECK")
print("-" * 40)
with connection.cursor() as cursor:
    # Check for any constraint violations
    cursor.execute("""
        SELECT 
            conname as constraint_name,
            contype as constraint_type,
            pg_get_constraintdef(oid) as definition
        FROM pg_constraint 
        WHERE conrelid = 'employer_app_supportticket'::regclass;
    """)
    
    constraints = cursor.fetchall()
    print(f"SupportTicket constraints: {len(constraints)}")
    for con_name, con_type, definition in constraints:
        print(f"  - {con_name}: {definition}")

# 6. Test data insertion
print("\n[6] DATA INSERTION TEST")
print("-" * 40)
try:
    # Try to create a test ticket
    test_ticket = SupportTicket(
        sender="test@example.com",
        subject="Database Test",
        message="Testing if database can store new data",
        status="open"
    )
    test_ticket.save()
    print(f"[OK] Successfully created test ticket: {test_ticket.id}")
    
    # Clean up test ticket
    test_ticket.delete()
    print("[OK] Test ticket cleaned up")
    
except Exception as e:
    print(f"[ERROR] Data insertion failed: {e}")

# 7. Check recent activity
print("\n[7] RECENT DATABASE ACTIVITY")
print("-" * 40)
with connection.cursor() as cursor:
    # Check recent tickets
    cursor.execute("""
        SELECT id, sender, created_at, status 
        FROM employer_app_supportticket 
        ORDER BY created_at DESC 
        LIMIT 5;
    """)
    
    recent_tickets = cursor.fetchall()
    print("Recent tickets:")
    for ticket in recent_tickets:
        print(f"  - {ticket[0]}: {ticket[1]} ({ticket[2]}) - {ticket[3]}")

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("If you see data counts > 0 and successful ORM queries, your database IS storing data.")
print("The issue is likely that pgAdmin is connected to the wrong database.")
print("Make sure pgAdmin connects to 'postgres' database, not 'Support'.")
print("=" * 80)
