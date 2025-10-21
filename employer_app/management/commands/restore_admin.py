from django.core.management.base import BaseCommand
from employer_app.models import SupportUser

class Command(BaseCommand):
    help = 'Restore or create the default admin user for the support system'

    def handle(self, *args, **options):
        DEFAULT_ADMIN_EMAIL = 'saipratap65@gmail.com'
        DEFAULT_ADMIN_PASSWORD = 'Sai@2002'
        
        # Check if admin exists (including soft-deleted ones)
        admin_user = SupportUser.objects.filter(email=DEFAULT_ADMIN_EMAIL).first()
        
        if not admin_user:
            # Create new admin if doesn't exist
            admin_user = SupportUser.objects.create(
                name='Admin',
                email=DEFAULT_ADMIN_EMAIL,
                password=DEFAULT_ADMIN_PASSWORD,
                role='head',
                is_active=True
            )
            self.stdout.write(
                self.style.SUCCESS(f'Successfully created admin user: {admin_user.name} ({admin_user.email})')
            )
        elif not admin_user.is_active:
            # Reactivate admin if soft-deleted
            admin_user.is_active = True
            admin_user.password = DEFAULT_ADMIN_PASSWORD  # Reset password
            admin_user.role = 'head'  # Ensure role is head
            admin_user.save()
            self.stdout.write(
                self.style.SUCCESS(f'Successfully restored admin user: {admin_user.name} ({admin_user.email})')
            )
        else:
            # Admin exists and is active, just reset password
            admin_user.password = DEFAULT_ADMIN_PASSWORD
            admin_user.role = 'head'  # Ensure role is head
            admin_user.save()
            self.stdout.write(
                self.style.SUCCESS(f'Admin user already exists and is active: {admin_user.name} ({admin_user.email})')
            )
