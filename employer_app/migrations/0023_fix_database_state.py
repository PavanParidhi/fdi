# Generated manually to fix database state
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('employer_app', '0022_fix_duplicate_columns'),
    ]

    operations = [
        # First, let's clean up any existing duplicates by keeping the most recent one
        migrations.RunSQL(
            """
            DELETE FROM employer_app_assessment 
            WHERE id NOT IN (
                SELECT MAX(id) 
                FROM employer_app_assessment 
                GROUP BY name
            );
            """,
            reverse_sql=migrations.RunSQL.noop,
        ),
        
        # Then add the unique constraint
        migrations.AlterField(
            model_name='assessment',
            name='name',
            field=models.CharField(max_length=255, unique=True),
        ),
    ]
