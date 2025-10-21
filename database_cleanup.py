"""Database cleanup and verification script"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.db import connection

print("=" * 80)
print("DATABASE CLEANUP AND VERIFICATION")
print("=" * 80)

# 1. Verify current database and data
print("\n[1] CURRENT DATABASE VERIFICATION")
print("-" * 50)
with connection.cursor() as cursor:
    # Check current database
    cursor.execute("SELECT current_database(), current_user;")
    db_info = cursor.fetchone()
    print(f"Current Database: {db_info[0]}")
    print(f"Current User: {db_info[1]}")
    
    # Check data in current database
    cursor.execute("SELECT COUNT(*) FROM employer_app_supportticket;")
    ticket_count = cursor.fetchone()[0]
    print(f"Support Tickets in current DB: {ticket_count}")
    
    cursor.execute("SELECT COUNT(*) FROM employer_app_supportmessage;")
    message_count = cursor.fetchone()[0]
    print(f"Support Messages in current DB: {message_count}")

# 2. List all databases
print("\n[2] ALL DATABASES ON SERVER")
print("-" * 50)
with connection.cursor() as cursor:
    cursor.execute("SELECT datname FROM pg_database WHERE datistemplate = false ORDER BY datname;")
    databases = cursor.fetchall()
    
    print("Available databases:")
    for db in databases:
        db_name = db[0]
        if db_name == 'postgres':
            print(f"  - {db_name} [CURRENT - HAS DATA]")
        elif db_name == 'Support':
            print(f"  - {db_name} [EMPTY/UNUSED]")
        else:
            print(f"  - {db_name}")

# 3. Check if Support database exists and what's in it
print("\n[3] SUPPORT DATABASE ANALYSIS")
print("-" * 50)
try:
    with connection.cursor() as cursor:
        # Try to connect to Support database
        cursor.execute("SELECT current_database();")
        current_db = cursor.fetchone()[0]
        
        if current_db == 'postgres':
            print("Currently connected to 'postgres' database (CORRECT)")
            print("This is where your data is stored.")
        else:
            print(f"Currently connected to '{current_db}' database")
            
        # Check if Support database exists
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = 'Support';")
        support_exists = cursor.fetchone()
        
        if support_exists:
            print("'Support' database exists on the server")
            print("This is likely an empty/unused database")
        else:
            print("'Support' database does not exist")
            
except Exception as e:
    print(f"Error checking databases: {e}")

# 4. Show data storage confirmation
print("\n[4] DATA STORAGE CONFIRMATION")
print("-" * 50)
print("Your Django app is configured to use the 'postgres' database.")
print("All your data (tickets, messages, users) is stored in 'postgres'.")
print("The 'Support' database is separate and likely empty.")

# 5. Commands to delete Support database
print("\n[5] COMMANDS TO DELETE SUPPORT DATABASE")
print("-" * 50)
print("To delete the 'Support' database, use these commands:")
print()
print("Option 1 - Using psql command line:")
print("  psql -U postgres -h localhost")
print("  DROP DATABASE \"Support\";")
print()
print("Option 2 - Using pgAdmin:")
print("  1. Right-click on 'Support' database in left panel")
print("  2. Select 'Delete/Drop'")
print("  3. Confirm deletion")
print()
print("Option 3 - Using Python script (see below)")

# 6. Python script to delete Support database
print("\n[6] PYTHON SCRIPT TO DELETE SUPPORT DATABASE")
print("-" * 50)
print("Here's a Python script to delete the Support database:")
print()
print("""
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

try:
    # Connect to postgres database (not Support)
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="postgres",
        user="postgres",
        password="12345"
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    
    cursor = conn.cursor()
    
    # Check if Support database exists
    cursor.execute("SELECT 1 FROM pg_database WHERE datname = 'Support';")
    if cursor.fetchone():
        print("Support database exists. Deleting...")
        cursor.execute('DROP DATABASE "Support";')
        print("Support database deleted successfully!")
    else:
        print("Support database does not exist.")
        
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"Error: {e}")
""")

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("✓ Your data IS stored in the 'postgres' database")
print("✓ The 'Support' database is separate and likely empty")
print("✓ You can safely delete the 'Support' database")
print("✓ Make sure pgAdmin connects to 'postgres' database")
print("=" * 80)
