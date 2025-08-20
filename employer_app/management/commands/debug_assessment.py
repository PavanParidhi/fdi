from django.core.management.base import BaseCommand
from employer_app.models import Assessment, CandidateInvite, Question, Option, CybersecurityQuestion

class Command(BaseCommand):
    help = 'Debug assessment data to identify NoneType errors'

    def handle(self, *args, **options):
        self.stdout.write("=== DEBUGGING ASSESSMENT DATA ===")
        
        # Check all assessments
        assessments = Assessment.objects.all()
        self.stdout.write(f"\nTotal assessments: {assessments.count()}")
        
        for assessment in assessments:
            self.stdout.write(f"\nAssessment ID: {assessment.id}")
            self.stdout.write(f"Name: {assessment.name}")
            self.stdout.write(f"Language: {assessment.language} (type: {type(assessment.language)})")
            self.stdout.write(f"Level: {assessment.level}")
            self.stdout.write(f"Questions count: {assessment.questions.count()}")
            
            # Check if language is None
            if assessment.language is None:
                self.stdout.write(self.style.WARNING("⚠️  WARNING: Language is None!"))
            
            # Check related questions
            questions = assessment.questions.all()
            self.stdout.write(f"Manual questions: {questions.count()}")
            
            # Check candidate invites
            invites = CandidateInvite.objects.filter(assessment=assessment)
            self.stdout.write(f"Candidate invites: {invites.count()}")
            
            for invite in invites:
                self.stdout.write(f"  - Invite {invite.id}: {invite.name} ({invite.email})")
                self.stdout.write(f"    Token: {invite.token}")
                self.stdout.write(f"    Submitted: {invite.submitted}")
                self.stdout.write(f"    Question order: {invite.question_order}")

        # Test model mappings
        self.stdout.write("\n=== DEBUGGING MODEL MAPPINGS ===")
        
        from employer_app.views import MODEL_MAP, LEVEL_MAP
        
        self.stdout.write("MODEL_MAP:")
        for key, value in MODEL_MAP.items():
            self.stdout.write(f"  '{key}': {value}")
        
        self.stdout.write("\nLEVEL_MAP:")
        for key, value in LEVEL_MAP.items():
            self.stdout.write(f"  '{key}': {value}")

        # Test language handling
        self.stdout.write("\n=== TESTING LANGUAGE HANDLING ===")
        
        # Test with None language
        language = None
        self.stdout.write(f"Original language: {language}")
        
        try:
            language_lower = language.lower() if language else None
            self.stdout.write(f"After null check: {language_lower}")
        except Exception as e:
            self.stdout.write(f"Error: {e}")
        
        # Test with string language
        language = "Python"
        self.stdout.write(f"Original language: {language}")
        
        try:
            language_lower = language.lower() if language else None
            self.stdout.write(f"After null check: {language_lower}")
        except Exception as e:
            self.stdout.write(f"Error: {e}")

        # Check specific assessment
        self.stdout.write("\n=== CHECKING ASSESSMENT 2 ===")
        
        try:
            assessment = Assessment.objects.get(id=2)
            self.stdout.write(f"Assessment found: {assessment.name}")
            self.stdout.write(f"Language: {assessment.language}")
            self.stdout.write(f"Level: {assessment.level}")
            
            # Test the exact code that might be failing
            language = assessment.language
            self.stdout.write(f"Language variable: {language}")
            
            if language is None:
                self.stdout.write(self.style.ERROR("Language is None - this would cause the error!"))
                language_lower = None
            else:
                language_lower = language.lower()
            
            self.stdout.write(f"Language lower: {language_lower}")
            
            model = MODEL_MAP.get(language_lower)
            self.stdout.write(f"Model: {model}")
            
        except Assessment.DoesNotExist:
            self.stdout.write(self.style.ERROR(f"Assessment 2 not found"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error: {e}"))
