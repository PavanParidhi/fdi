"""Management command to migrate legacy SupportTicket.message blobs into SupportMessage rows.

Usage:
  python manage.py migrate_support_messages [--dry-run] [--clear-old]

Options:
  --dry-run    Show what would be migrated without writing to DB.
  --clear-old  After migrating, clear the legacy `message` field on the ticket.
"""
from django.core.management.base import BaseCommand, CommandError
from employer_app.models import SupportTicket, SupportMessage
import re
from django.utils import timezone

LINE_RE = re.compile(r"^\[(?P<ts>[^\]]+)\]\s*(?P<sender>[^|:\n]+)(?:\|(?P<role>[^:]+))?:\s*(?P<text>.*)$")

class Command(BaseCommand):
    help = 'Migrate legacy ticket.message blobs into SupportMessage rows.'

    def add_arguments(self, parser):
        parser.add_argument('--dry-run', action='store_true', help='Do not write to DB; just show what would be migrated')
        parser.add_argument('--clear-old', action='store_true', help='Clear legacy ticket.message after migrating')
        parser.add_argument('--limit', type=int, default=0, help='Limit number of tickets to migrate (0=all)')

    def handle(self, *args, **options):
        dry_run = options['dry_run']
        clear_old = options['clear_old']
        limit = options['limit']

        qs = SupportTicket.objects.all().order_by('created_at')
        if limit > 0:
            qs = qs[:limit]

        total_created = 0
        for ticket in qs:
            blob = (ticket.message or '').strip()
            if not blob:
                continue

            # If persistent messages already exist, skip by default
            if ticket.messages.exists():
                self.stdout.write(self.style.WARNING(f"Skipping ticket {ticket.id}: messages already exist"))
                continue

            lines = [l for l in blob.splitlines() if l.strip()]
            if not lines:
                continue

            for l in lines:
                m = LINE_RE.match(l)
                if m:
                    ts = m.group('ts')
                    sender = m.group('sender').strip()
                    role = (m.group('role') or '').strip() or None
                    text = m.group('text')
                else:
                    # fallback: treat whole line as text
                    ts = None
                    sender = ''
                    role = 'user'
                    text = l

                self.stdout.write(f"Ticket {ticket.id}: -> {sender} ({role}) {text[:60]}")
                if not dry_run:
                    msg = SupportMessage.objects.create(ticket=ticket, sender=sender or 'anonymous', role=role or 'user', text=text)
                    total_created += 1

            if clear_old and not dry_run:
                ticket.message = ''
                ticket.save()

        self.stdout.write(self.style.SUCCESS(f"Done. Created {total_created} SupportMessage rows."))
