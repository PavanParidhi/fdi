from django.core.management.base import BaseCommand
from employer_app.models import SupportUser

class Command(BaseCommand):
    help = 'Create the first head/admin user for the support system'

    def add_arguments(self, parser):
        parser.add_argument('--name', type=str, required=True, help='Full name of the head user')
        parser.add_argument('--email', type=str, required=True, help='Email of the head user')
        parser.add_argument('--password', type=str, required=True, help='Password for the head user')

    def handle(self, *args, **options):
        name = options['name']
        email = options['email']
        password = options['password']

        # Check if any users already exist
        if SupportUser.objects.exists():
            self.stdout.write(
                self.style.WARNING('Users already exist. Only the first user can be created as head.')
            )
            return

        # Create the head user
        try:
            head_user = SupportUser.objects.create(
                name=name,
                email=email,
                password=password,  # Store plain text password
                role='head'
            )
            self.stdout.write(
                self.style.SUCCESS(f'Successfully created head user: {head_user.name} ({head_user.email})')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Failed to create head user: {str(e)}')
            )
