# Generated manually to fix duplicate column issue
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('employer_app', '0021_add_package_field'),
    ]

    operations = [
        # Check if subscription_status exists, if not add it
        migrations.RunSQL(
            """
            IF NOT EXISTS (SELECT * FROM INFORMATION_SCHEMA.COLUMNS 
                          WHERE TABLE_NAME = 'employer_app_employer' 
                          AND COLUMN_NAME = 'subscription_status')
            BEGIN
                ALTER TABLE employer_app_employer 
                ADD subscription_status NVARCHAR(50) NOT NULL DEFAULT 'active'
            END
            """,
            reverse_sql="SELECT 1",  # No reverse operation needed
        ),
        
        # Check if package exists, if not add it
        migrations.RunSQL(
            """
            IF NOT EXISTS (SELECT * FROM INFORMATION_SCHEMA.COLUMNS 
                          WHERE TABLE_NAME = 'employer_app_employer' 
                          AND COLUMN_NAME = 'package')
            BEGIN
                ALTER TABLE employer_app_employer 
                ADD package NVARCHAR(50) NOT NULL DEFAULT 'basic'
            END
            """,
            reverse_sql="SELECT 1",  # No reverse operation needed
        ),
    ]
