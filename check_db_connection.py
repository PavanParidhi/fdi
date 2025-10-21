"""Check which database Django is actually connected to"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.db import connection

print("=" * 70)
print("DATABASE CONNECTION CHECK")
print("=" * 70)

with connection.cursor() as cursor:
    # Get current database info
    cursor.execute("SELECT current_database(), current_user, version();")
    db_info = cursor.fetchone()
    
    print(f"Database Name: {db_info[0]}")
    print(f"Current User: {db_info[1]}")
    print(f"PostgreSQL Version: {db_info[2].split(',')[0]}")
    
    # Check if support tables exist
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_name IN ('employer_app_supportticket', 'employer_app_supportmessage', 'employer_app_supportuser')
        ORDER BY table_name;
    """)
    
    support_tables = cursor.fetchall()
    
    print(f"\nSupport Tables Found: {len(support_tables)}")
    for table in support_tables:
        print(f"  [OK] {table[0]}")
    
    if len(support_tables) == 3:
        print("\n[SUCCESS] All support tables exist in this database!")
        print("\nIn pgAdmin, make sure you're connected to:")
        print(f"  Database: {db_info[0]}")
        print(f"  User: {db_info[1]}")
    else:
        print("\n[ERROR] Support tables missing! Wrong database.")
        print("\nMake sure pgAdmin is connected to the 'postgres' database,")
        print("not 'Support' or any other database name.")

print("=" * 70)
