"""Test script to show exactly which database and tables are available"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.db import connection

print("=" * 70)
print("DATABASE CONNECTION TEST FOR PGADMIN")
print("=" * 70)

with connection.cursor() as cursor:
    # Get current database info
    cursor.execute("SELECT current_database(), current_user, inet_server_addr(), inet_server_port();")
    db_info = cursor.fetchone()
    
    print(f"Database Name: {db_info[0]}")
    print(f"Current User: {db_info[1]}")
    print(f"Server Address: {db_info[2] or 'localhost'}")
    print(f"Server Port: {db_info[3] or '5432'}")
    
    # List all tables
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_name LIKE 'employer_app_%'
        ORDER BY table_name;
    """)
    
    tables = cursor.fetchall()
    
    print(f"\nTables available (total: {len(tables)}):")
    for table in tables:
        print(f"  - {table[0]}")
    
    # Test a specific query
    print(f"\nTesting SupportTicket query:")
    try:
        cursor.execute("SELECT COUNT(*) FROM employer_app_supportticket;")
        count = cursor.fetchone()[0]
        print(f"  - SupportTicket count: {count}")
        
        # Show sample data
        cursor.execute("SELECT id, sender, subject, status FROM employer_app_supportticket LIMIT 3;")
        rows = cursor.fetchall()
        print(f"  - Sample tickets:")
        for row in rows:
            print(f"    * ID: {row[0]}, Sender: {row[1]}, Subject: {row[2]}, Status: {row[3]}")
            
    except Exception as e:
        print(f"  - ERROR: {e}")

print("\n" + "=" * 70)
print("INSTRUCTIONS FOR PGADMIN")
print("=" * 70)
print("1. In pgAdmin, make sure you're connected to database: postgres")
print("2. NOT 'Support' or any other database name")
print("3. Connection details should be:")
print("   - Host: localhost")
print("   - Port: 5432") 
print("   - Database: postgres")
print("   - Username: postgres")
print("   - Password: 12345")
print("4. After connecting, try: SELECT * FROM employer_app_supportticket LIMIT 5;")
print("=" * 70)
