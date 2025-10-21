#!/usr/bin/env python
"""
Script to fix migration state when columns already exist in database
Run this script in your VM environment to resolve the duplicate column issue
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.db import connection
from django.core.management import execute_from_command_line

def check_column_exists(table_name, column_name):
    """Check if a column exists in the database"""
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT COUNT(*) 
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_NAME = %s AND COLUMN_NAME = %s
        """, [table_name, column_name])
        return cursor.fetchone()[0] > 0

def fix_migration_state():
    """Fix the migration state by marking migrations as applied"""
    print("🔍 Checking database state...")
    
    # Check if columns exist
    subscription_exists = check_column_exists('employer_app_employer', 'subscription_status')
    package_exists = check_column_exists('employer_app_employer', 'package')
    
    print(f"📊 Database state:")
    print(f"   - subscription_status column exists: {subscription_exists}")
    print(f"   - package column exists: {package_exists}")
    
    if subscription_exists and package_exists:
        print("✅ Both columns already exist in database")
        print("🔧 Marking migrations as applied...")
        
        # Mark the problematic migration as fake-applied
        try:
            execute_from_command_line(['manage.py', 'migrate', 'employer_app', '0022', '--fake'])
            print("✅ Migration 0022 marked as applied")
        except Exception as e:
            print(f"❌ Error marking migration as applied: {e}")
            
        # Try to run any remaining migrations
        try:
            execute_from_command_line(['manage.py', 'migrate'])
            print("✅ All migrations completed successfully")
        except Exception as e:
            print(f"❌ Error running migrations: {e}")
    else:
        print("❌ Required columns are missing from database")
        print("   Please run: python manage.py migrate")

if __name__ == '__main__':
    fix_migration_state()
