from django.core.management.base import BaseCommand
from employer_app.models import Assessment
from django.db import transaction

class Command(BaseCommand):
    help = 'Clean up duplicate assessments by keeping the most recent one for each name'

    def add_arguments(self, parser):
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be deleted without actually deleting',
        )

    def handle(self, *args, **options):
        dry_run = options['dry_run']
        
        # Find assessments with duplicate names
        from django.db.models import Count
        duplicate_names = Assessment.objects.values('name').annotate(
            count=Count('id')
        ).filter(count__gt=1).values_list('name', flat=True)
        
        if not duplicate_names:
            self.stdout.write(
                self.style.SUCCESS('No duplicate assessments found.')
            )
            return
        
        self.stdout.write(
            self.style.WARNING(f'Found {len(duplicate_names)} assessment names with duplicates:')
        )
        
        total_deleted = 0
        
        for name in duplicate_names:
            # Get all assessments with this name, ordered by ID (oldest first)
            assessments = Assessment.objects.filter(name=name).order_by('id')
            
            self.stdout.write(f'\nAssessment name: "{name}"')
            self.stdout.write(f'  Total count: {assessments.count()}')
            
            # Keep the most recent one (highest ID), delete the rest
            to_keep = assessments.last()
            to_delete = assessments.exclude(id=to_keep.id)
            
            self.stdout.write(f'  Keeping: ID {to_keep.id} (created: {to_keep.created_at})')
            
            for assessment in to_delete:
                self.stdout.write(f'  {"Would delete" if dry_run else "Deleting"}: ID {assessment.id} (created: {assessment.created_at})')
            
            if not dry_run:
                with transaction.atomic():
                    deleted_count, _ = to_delete.delete()
                    total_deleted += deleted_count
                    self.stdout.write(f'  Deleted {deleted_count} duplicate(s)')
            else:
                total_deleted += to_delete.count()
                self.stdout.write(f'  Would delete {to_delete.count()} duplicate(s)')
        
        if dry_run:
            self.stdout.write(
                self.style.WARNING(f'\nDRY RUN: Would delete {total_deleted} duplicate assessments.')
            )
            self.stdout.write('Run without --dry-run to actually delete them.')
        else:
            self.stdout.write(
                self.style.SUCCESS(f'\nSuccessfully deleted {total_deleted} duplicate assessments.')
            )
