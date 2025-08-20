from django.core.management.base import BaseCommand
from employer_app.models import Assessment
from django.db import models

class Command(BaseCommand):
    help = 'Fix existing assessments that have None values for language and level'

    def handle(self, *args, **options):
        # Get all assessments with None language or level
        assessments = Assessment.objects.filter(
            models.Q(language__isnull=True) | 
            models.Q(level__isnull=True)
        )
        
        if not assessments.exists():
            self.stdout.write(
                self.style.SUCCESS('No assessments found with None language or level.')
            )
            return
        
        self.stdout.write(f'Found {assessments.count()} assessments to fix...')
        
        # Set default values for assessments
        updated_count = 0
        for assessment in assessments:
            # Set default language and level if they are None
            if assessment.language is None:
                assessment.language = 'python'  # Default to python
                self.stdout.write(f'Setting language to "python" for assessment: {assessment.name}')
            
            if assessment.level is None:
                assessment.level = 'intermediate'  # Default to intermediate
                self.stdout.write(f'Setting level to "intermediate" for assessment: {assessment.name}')
            
            assessment.save()
            updated_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully updated {updated_count} assessments.')
        )
