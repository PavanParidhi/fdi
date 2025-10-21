from django.core.management.base import BaseCommand
from django.db import transaction
from employer_app.models import SupportTicket


class Command(BaseCommand):
    help = 'Migrate non-numeric SupportTicket IDs (e.g. UUIDs) to new zero-padded numeric IDs. Prints mapping of old->new IDs. Use --delete-old to remove old records after migration.'

    def add_arguments(self, parser):
        parser.add_argument('--delete-old', action='store_true', help='Delete old non-numeric tickets after migration')

    def handle(self, *args, **options):
        delete_old = options['delete_old']
        tickets = SupportTicket.objects.all().order_by('created_at')
        mapping = []

        for t in tickets:
            # Skip already-numeric ids
            tid = str(t.id)
            if tid.isdigit():
                continue

            self.stdout.write(f'Migrating ticket {tid}...')
            with transaction.atomic():
                # Create a new ticket without specifying id so model.save() assigns numeric id
                new = SupportTicket.objects.create(
                    source=t.source,
                    sender=t.sender,
                    subject=t.subject,
                    message=t.message,
                    status=t.status,
                    resolved_by=t.resolved_by,
                    resolved_at=t.resolved_at,
                )
                # Try to preserve created_at timestamp if possible
                try:
                    new.created_at = t.created_at
                    new.save(update_fields=['created_at'])
                except Exception:
                    # ignore if DB doesn't allow updating auto_now_add
                    pass

                mapping.append((tid, new.id))

                if delete_old:
                    t.delete()

        if mapping:
            self.stdout.write('\nMigration complete. Mappings (old -> new):')
            for old, new in mapping:
                self.stdout.write(f'{old} -> {new}')
            if not delete_old:
                self.stdout.write('\nNote: old tickets were NOT deleted. Run again with --delete-old to remove originals.')
        else:
            self.stdout.write('No non-numeric ticket IDs found. Nothing to do.')
