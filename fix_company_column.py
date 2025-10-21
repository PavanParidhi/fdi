"""
Quick script to manually add the missing 'company' column to SupportTicket table.
This fixes the migration state mismatch.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.db import connection

print("Fixing SupportTicket table - Adding missing 'company' column")
print("=" * 60)

with connection.cursor() as cursor:
    try:
        # Check if column exists
        cursor.execute("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name='employer_app_supportticket' 
            AND column_name='company';
        """)
        result = cursor.fetchone()
        
        if result:
            print("[INFO] Column 'company' already exists!")
        else:
            print("[INFO] Column 'company' not found. Adding it now...")
            # Add the column
            cursor.execute("""
                ALTER TABLE employer_app_supportticket 
                ADD COLUMN company VARCHAR(255) NULL;
            """)
            print("[SUCCESS] Column 'company' added successfully!")
            
        # Verify it now exists
        cursor.execute("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name='employer_app_supportticket' 
            AND column_name='company';
        """)
        result = cursor.fetchone()
        
        if result:
            print("[VERIFIED] Column 'company' exists in the database.")
        else:
            print("[ERROR] Column 'company' still doesn't exist!")
            
    except Exception as e:
        print(f"[ERROR] Failed: {e}")
        print("\nAlternative: Try running: python manage.py migrate --fake-initial")

print("\n[DONE] You can now refresh the support tickets page!")

