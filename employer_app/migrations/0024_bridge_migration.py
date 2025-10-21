# Generated manually to bridge migration gap
from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('employer_app', '0023_fix_database_state'),
    ]

    operations = [
        # This is a bridge migration to maintain proper dependency chain
        # No actual operations needed - just maintaining the sequence
        migrations.RunSQL(
            "SELECT 1",
            reverse_sql="SELECT 1",
        ),
    ]
