from django.db import models
from django.db import transaction
from django.utils import timezone
import random
from datetime import timedelta
import uuid


class Employer(models.Model):
    # Registration Fields
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=50)
    role = models.CharField(max_length=100)
    organization_name = models.CharField(max_length=50)
    registration_timestamp = models.DateTimeField(auto_now_add=True)
    old_password = models.CharField(max_length=50, blank=True, null=True)

    # Login and OTP Fields
    last_login_timestamp = models.DateTimeField(null=True, blank=True)
    login_otp = models.CharField(max_length=6, null=True, blank=True)
    login_otp_sent_timestamp = models.DateTimeField(null=True, blank=True)
    login_otp_expiry_timestamp = models.DateTimeField(null=True, blank=True)

    # Password Reset Fields
    forgot_password_timestamp = models.DateTimeField(null=True, blank=True)
    reset_otp = models.CharField(max_length=6, null=True, blank=True)
    reset_otp_sent_timestamp = models.DateTimeField(null=True, blank=True)
    reset_otp_expiry_timestamp = models.DateTimeField(null=True, blank=True)
    password_reset_timestamp = models.DateTimeField(null=True, blank=True)

    # Security Fields
    failed_login_attempts = models.IntegerField(default=0)
    failed_otp_attempts = models.IntegerField(default=0)
    account_blocked_until = models.DateTimeField(null=True, blank=True)
    otp_blocked_until = models.DateTimeField(null=True, blank=True)
    
    # Interview/Assessment Fields
    interviews_left = models.IntegerField(default=10)  # Number of interviews/assessments remaining
    
    # Subscription Fields
    subscription_status = models.CharField(max_length=50, default='active')
    package = models.CharField(max_length=50, default='basic')

    def save(self, *args, **kwargs):
        if not self.registration_timestamp:
            from django.utils import timezone
            self.registration_timestamp = timezone.now()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email

    def generate_login_otp(self):
        from django.utils import timezone
        self.login_otp = str(random.randint(100000, 999999))
        self.login_otp = '123456'
        self.login_otp_sent_timestamp = timezone.now()
        self.login_otp_expiry_timestamp = timezone.now() + timedelta(seconds=120)
        self.save()

    def generate_reset_otp(self):
        from django.utils import timezone
        self.reset_otp = str(random.randint(100000, 999999))
        self.reset_otp_sent_timestamp = timezone.now()
        self.reset_otp_expiry_timestamp = timezone.now() + timedelta(minutes=2)
        self.save()


class Assessment(models.Model):
    employer = models.ForeignKey("Employer", on_delete=models.CASCADE, related_name="assessments", null=True, blank=True)
    ASSESSMENT_TYPE_CHOICES = [
        ("manual", "Manual"),
        ("automatic", "Automatic"),
    ]

    BUILDER_CHOICES = [
        ("pre-built", "Use Pre-Built Assessment"),
        ("library-questions", "Start Using Library Questions"),
    ]

    LEVEL_CHOICES = [
        ("fresher", "Fresher (0-1 Year)"),
        ("intermediate", "Intermediate (1-3 Years)"),
        ("experience", "Experience (3+ Years)"),
    ]

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    type = models.CharField(max_length=50, choices=ASSESSMENT_TYPE_CHOICES, default="automatic")
    builder = models.CharField(max_length=50, choices=BUILDER_CHOICES, blank=True, null=True)
    level = models.CharField(max_length=50, choices=LEVEL_CHOICES, blank=True, null=True)
    language = models.CharField(max_length=100, blank=True, null=True)
    tags = models.CharField(max_length=255, blank=True)
    total_time = models.DurationField(default=timedelta(minutes=30))
    # Human-readable copy of total time for DB visibility (HH:MM)
    total_time_display = models.CharField(max_length=16, blank=True, null=True)
    total_points = models.PositiveIntegerField(default=0)
    start_time = models.DateTimeField(null=True, blank=True)
    end_time = models.DateTimeField(null=True, blank=True)
    time_limit = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)   # in minutes


    private_invite_password = models.CharField(max_length=128, blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        """
        Keep `total_time_display` in sync with `total_time`.
        Format: HH:MM (hours can be > 24).
        """
        if self.total_time is not None:
            # total_seconds() returns float and includes microseconds; convert to int
            total_seconds = int(self.total_time.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            self.total_time_display = f"{hours:02d}:{minutes:02d}"
        else:
            self.total_time_display = None

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Question(models.Model):
    QUESTION_TYPES = [
        ("MCQ", "Multiple Choice"),
        ("MSQ", "Multiple Selection"),
        ("Text", " Essay Type"),
        ("Text Drop Down", "Text Drop Down"),
        ("Fill", " Text-Entry"),
        ("Code", "Coding"),
        ("Upload", "File Upload"),
    ]

    DIFFICULTY_LEVELS = [
        ("Basic", "Basic"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
    ]

    DEPTH_OF_KNOWLEDGE = [
        ("Recall", "Recall & Reproduction"),
        ("Skill", "Skills/Concepts"),
        ("Strategic", "Strategic Thinking"),
        ("Extended", "Extended Thinking"),
    ]

    DOMAIN_CHOICES = [
        ("TECH", "TECH"),
        ("NON-TECH", "NON-TECH"),
    ]

    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name="questions")
    question_text = models.TextField()
    topic = models.CharField(max_length=255)
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES, default="MCQ")
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_LEVELS, default="Intermediate")
    depth_of_knowledge = models.CharField(max_length=20, choices=DEPTH_OF_KNOWLEDGE, default="Skill")
    domain = models.CharField(max_length=10, choices=DOMAIN_CHOICES, default="TECH")
    time_limit = models.DurationField(default="00:05:00")
    points = models.PositiveIntegerField(default=2)



    def __str__(self):
        return self.question_text[:80]


class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="options")
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text


class Reviewer(models.Model):
    REVIEWER_TYPE_CHOICES = [
        ("external", "External Reviewer"),
        ("team", "Team Member"),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField()
    password = models.CharField(max_length=128)
    reviewer_type = models.CharField(max_length=20, choices=REVIEWER_TYPE_CHOICES)
    assigned_assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name="reviewers")

    def __str__(self):
        return f"{self.name} ({self.email})"



class AdvancedDevOpsQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=50)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=50)
    domain = models.CharField(max_length=50)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField()
    correct_answers = models.JSONField()

    def __str__(self):
        return self.question_text_full
class CybersecurityQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=50)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField()
    correct_answers = models.JSONField()

    def __str__(self):
        return f"{self.question_id}: {self.question_text_full[:50]}"
class CybersecurityQuestion_Adv(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=50)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField(default=list)
    correct_answers = models.JSONField(default=list)

    def __str__(self):
            return f"{self.question_id}: {self.question_text_full[:50]}"

class JavaScriptQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=50)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField(default=list)
    correct_answers = models.JSONField(default=list)

    def __str__(self):
        return self.question_text_full
class TestingQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=100)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField(default=list)
    correct_answers = models.JSONField(default=list)

    def __str__(self):
        return self.question_text_full
class SQLQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=100)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField(default=list)
    correct_answers = models.JSONField(default=list)

    def __str__(self):
        return self.question_text_full
class PythonQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=100)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField(default=list)
    correct_answers = models.JSONField(default=list)

    def __str__(self):
        return self.question_text_full
class SAPSDQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=100)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=20)
    topic = models.CharField(max_length=100)
    options = models.JSONField()
    correct_answers = models.JSONField()

    def __str__(self):
        return f"{self.question_id}: {self.question_text_full[:50]}"
class JavaQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=100)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=20)
    topic = models.CharField(max_length=100)
    options = models.JSONField()
    correct_answers = models.JSONField()

    def __str__(self):
        return f"{self.question_id}: {self.question_text_full[:50]}"
class CSharpQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=100)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField(default=list)
    correct_answers = models.JSONField(default=list)

    def __str__(self):
        return f"{self.question_id}: {self.question_text_full[:50]}"
class CppQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=50)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField(default=list)
    correct_answers = models.JSONField(default=list)

    def __str__(self):
        return f"{self.question_id}: {self.question_text_full[:50]}"
class DataScienceQuestion(models.Model):
    question_id = models.CharField(max_length=100, unique=True)
    question_text_full = models.TextField()
    question_type = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    depth_of_knowledge = models.CharField(max_length=100)
    domain = models.CharField(max_length=100)
    points = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    topic = models.CharField(max_length=100)
    options = models.JSONField(default=list)
    correct_answers = models.JSONField(default=list)

    def __str__(self):
        return f"{self.question_id}: {self.question_text_full[:50]}"


class CandidateInvite(models.Model):
    pan_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    assessment = models.ForeignKey('Assessment', on_delete=models.CASCADE)
    employer = models.ForeignKey('Employer', on_delete=models.CASCADE, null=True, blank=True)
    token = models.CharField(max_length=64, unique=True, default=uuid.uuid4)
    question_order = models.JSONField(default=list)  # Store jumbled order
    submitted = models.BooleanField(default=False)
    feedback_submitted = models.BooleanField(default=False)
    start_time = models.DateTimeField(null=True, blank=True)
    end_time = models.DateTimeField(null=True, blank=True)
    time_zone = models.CharField(max_length=64, blank=True, null=True, default='UTC')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expiry_date = models.DateTimeField(null=True, blank=True)  # <-- New field
 
    class Meta:
        unique_together = ('pan_number', 'assessment')  # Ensure unique per assessment

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.pan_number})"
class CandidateDetail(models.Model):
    pan_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True, null=True)
    token = models.CharField(max_length=64, unique=True, default=uuid.uuid4)
    result = models.CharField(max_length=50, default='Pending')
    interview_status = models.CharField(max_length=50, default='Not Selected')
    feedback = models.TextField(blank=True, null=True)  # Store candidate feedback
    date_created = models.DateField(auto_now_add=True)
    invited_on = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.pan_number})"
    
class CandidateAnswer(models.Model):
    candidate_invite = models.ForeignKey('CandidateInvite', on_delete=models.CASCADE)
    question_id = models.CharField(max_length=100)
    question_order = models.IntegerField()
    candidate_option = models.CharField(max_length=10)
    correct_options = models.JSONField()
    is_correct = models.BooleanField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.candidate_invite.name} - Q{self.question_order}: {self.candidate_option} ({'Correct' if self.is_correct else 'Incorrect'})"


class DetectionLog(models.Model):
    # Fields expected by DetectionLogAdmin in admin.py
    timestamp = models.DateTimeField(auto_now_add=True)
    person_count = models.IntegerField(default=0)
    detected_objects = models.JSONField(default=list, blank=True)
    session_id = models.CharField(max_length=255, blank=True, null=True)
    ip_address = models.CharField(max_length=45, blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    candidate_invite = models.ForeignKey('CandidateInvite', on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"Detection @ {self.timestamp} ({self.person_count} people)"

class SupportTicket(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('assigned', 'Assigned'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed')
    ]

    id = models.CharField(max_length=64, primary_key=True)
    source = models.CharField(max_length=50, default='livechat')
    sender = models.CharField(max_length=255, blank=True, null=True)
    subject = models.CharField(max_length=255, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_by = models.CharField(max_length=255, blank=True, null=True)
    resolved_at = models.DateTimeField(blank=True, null=True)
    assigned_to = models.ForeignKey('SupportUser', on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_tickets')
    assigned_at = models.DateTimeField(null=True, blank=True)
    assigned_by = models.ForeignKey('SupportUser', on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_tickets_by')
    company = models.CharField(max_length=255, blank=True, null=True, help_text='Company name of the ticket sender')

    def save(self, *args, **kwargs):
        """
        Ensure new tickets get a zero-padded numeric id stored in the DB (e.g. "000001").
        If an id already exists (for example when restoring old tickets) we keep it.
        """
        # Only auto-generate when creating a new object without an id
        if not self.id or str(self.id).strip() == "":
            # Use a transaction to reduce race conditions. We compute the current max
            # numeric id among existing tickets that have purely-numeric ids.
            with transaction.atomic():
                max_num = 0
                # Collect numeric ids safely (ignore non-numeric existing ids)
                qs = SupportTicket.objects.all().values_list('id', flat=True)
                for val in qs:
                    try:
                        n = int(val)
                        if n > max_num:
                            max_num = n
                    except Exception:
                        # ignore non-numeric ids (UUIDs or other legacy values)
                        continue

                new_num = max_num + 1
                # store as zero-padded 6-digit string
                self.id = str(new_num).zfill(6)

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Ticket {self.id} ({self.status})"


class SupportUserRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    role = models.CharField(max_length=20, choices=[('agent', 'Support Agent')], default='agent')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    requested_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey('SupportUser', on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_requests')
    notes = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'employer_app_supportuserrequest'

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.get_status_display()}"


class SupportUser(models.Model):
    ROLE_CHOICES = [
        ('head', 'Head/Admin'),
        ('agent', 'Support Agent'),
    ]
    
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='agent')
    created_at = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    # Head approval workflow: agents can request upgrade
    is_admin_pending = models.BooleanField(default=False)
    created_by = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='created_users')
    
    # Agent activity and session management
    last_activity = models.DateTimeField(null=True, blank=True, help_text='Last activity timestamp for auto-logout')
    session_expiry = models.DateTimeField(null=True, blank=True, help_text='Session expiry time')
    is_online = models.BooleanField(default=False, help_text='Whether agent is currently online')
    last_message_time = models.DateTimeField(null=True, blank=True, help_text='Last time agent sent/received a message')

    class Meta:
        db_table = 'employer_app_supportuser'

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.get_role_display()}"
    
    def is_head(self):
        return self.role == 'head'
    
    def is_agent(self):
        return self.role == 'agent'
    
    def is_session_valid(self):
        """Check if agent session is still valid"""
        from django.utils import timezone
        if not self.is_online or not self.session_expiry:
            return False
        return timezone.now() < self.session_expiry
    
    def should_auto_logout(self):
        """Check if agent should be auto-logged out"""
        from django.utils import timezone
        now = timezone.now()
        
        # 24-hour absolute logout
        if self.session_expiry and now >= self.session_expiry:
            return True, '24-hour session expired'
        
        # 6-hour inactivity logout (based on last message)
        if self.last_message_time:
            time_since_last_message = now - self.last_message_time
            if time_since_last_message.total_seconds() > 6 * 3600:  # 6 hours
                return True, '6 hours of inactivity'
        
        return False, None
    
    def get_session_warning_time(self):
        """Get time remaining before auto-logout warning (5 minutes before)"""
        from django.utils import timezone
        now = timezone.now()
        
        # Check 24-hour warning
        if self.session_expiry:
            time_until_expiry = self.session_expiry - now
            if time_until_expiry.total_seconds() <= 300:  # 5 minutes
                return time_until_expiry.total_seconds()
        
        # Check 6-hour inactivity warning
        if self.last_message_time:
            time_since_last_message = now - self.last_message_time
            time_until_inactivity_logout = (6 * 3600) - time_since_last_message.total_seconds()
            if time_until_inactivity_logout <= 300:  # 5 minutes
                return time_until_inactivity_logout
        
        return None


class SupportMessage(models.Model):
    ROLE_CHOICES = [
        ('user', 'User'),
        ('agent', 'Agent'),
    ]

    ticket = models.ForeignKey(SupportTicket, on_delete=models.CASCADE, related_name='messages')
    sender = models.CharField(max_length=255, help_text='Sender display name or email')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.ticket.id} - {self.sender}: {self.text[:40]}"


class ChatConversation(models.Model):
    """General chat conversation (assistant mode) tied to a user"""
    CHAT_TYPE_CHOICES = [
        ('assistant', 'Assistant Chat'),
        ('live', 'Live Support Chat'),
    ]
    
    user_email = models.CharField(max_length=255, help_text='User email for this conversation')
    chat_type = models.CharField(max_length=20, choices=CHAT_TYPE_CHOICES, default='assistant')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"Chat {self.chat_type} - {self.user_email}"


class ChatMessage(models.Model):
    """Individual messages in chat conversations"""
    ROLE_CHOICES = [
        ('user', 'User'),
        ('assistant', 'Assistant'),
        ('agent', 'Agent'),
        ('system', 'System'),
    ]
    
    conversation = models.ForeignKey(ChatConversation, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    text = models.TextField()
    sender = models.CharField(max_length=255, blank=True, null=True, help_text='Sender name or email')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"{self.conversation.user_email} - {self.role}: {self.text[:40]}"


class InterviewCandidate(models.Model):
    interview_type = models.CharField(max_length=50)
    feedback_template = models.CharField(max_length=100)
    time_zone = models.CharField(max_length=50)
    candidate_name = models.CharField(max_length=100)
    pan_number = models.CharField(max_length=20)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField()
    interview_start_time = models.DateTimeField()
    interview_end_time = models.DateTimeField()
    token = models.CharField(max_length=64, default=uuid.uuid4)
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Terminated', 'Terminated'),
        ('Qualified', 'Qualified'),
        ('Disqualified', 'Disqualified'),
        ('No Show', 'No Show'),
    ]
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pending')
    invited = models.BooleanField(default=False)
    session_expired = models.BooleanField(default=False, help_text="True if both parties have connected and session should be expired")
    
    # Add this missing field
    feedback_submitted = models.BooleanField(default=False)
    candidate_feedback = models.TextField(blank=True, null=True, help_text="Feedback from the candidate about the interview experience")
    
    # Add fields to track who created/scheduled the interview
    created_by = models.ForeignKey('Employer', on_delete=models.CASCADE, null=True, blank=True, related_name='created_interviews')
    interviewer = models.ForeignKey('Employer', on_delete=models.CASCADE, null=True, blank=True, related_name='interviewed_candidates')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_dynamic_status(self):
        """Determine the current status based on interview state and feedback"""
        from django.utils import timezone
        
        # If status is already set to Terminated, respect that
        if self.status == 'Terminated':
            return 'Terminated'
        
        # Check if interview was terminated due to violations
        # Since DetectionLog doesn't have interview_candidate field, 
        # we need to check if there's a way to link them or skip this check
        violation_logs = 0  # Default to 0 since we can't check violations
        
        # If there's a way to link interview candidates to detection logs via session_id or token:
        # violation_logs = DetectionLog.objects.filter(
        #     session_id=self.token,  # or some other way to link them
        #     person_count__in=[0, 2, 3, 4, 5]  # Violation indicators
        # ).count()
        
        if violation_logs >= 4:  # Maximum violations reached
            return 'Terminated'
        
        # Check if feedback exists
        try:
            feedback = InterviewFeedback.objects.get(interview_candidate=self)
            if feedback.recommend_to_hire:
                if feedback.recommend_to_hire == 'Qualified':
                    return 'Qualified'
                elif feedback.recommend_to_hire == 'Disqualified':
                    return 'Disqualified'
                elif feedback.recommend_to_hire == 'No Show':
                    return 'No Show'
                elif feedback.recommend_to_hire == 'On Hold':
                    return 'On Hold'
                elif feedback.recommend_to_hire == 'To be Rescheduled':
                    return 'To be Rescheduled'
            return 'Completed'  # Feedback submitted but no clear recommendation
        except InterviewFeedback.DoesNotExist:
            pass
        
        # Check if interview time has passed
        now = timezone.now()
        if now > self.interview_end_time:
            if not self.session_expired:
                return 'No Show'  # Time passed but session never started
            else:
                return 'Completed'  # Session happened but no feedback yet
        elif now >= self.interview_start_time and now <= self.interview_end_time:
            if self.session_expired:
                return 'In Progress'  # Currently happening
        
        # Default to current status or Pending
        return self.status

    def __str__(self):
        return f"{self.candidate_name} ({self.pan_number})"
    
class InterviewFeedback(models.Model):
    # Link to the interview session
    interview_candidate = models.OneToOneField(
        'InterviewCandidate', 
        on_delete=models.CASCADE, 
        related_name='feedback'
    )
    interviewer = models.ForeignKey(
        'Employer', 
        on_delete=models.CASCADE, 
        related_name='given_feedbacks'
    )
    
    # Session details
    session_id = models.CharField(max_length=100, blank=True, null=True)
    total_time = models.CharField(max_length=20, blank=True, null=True)
    
    # Rating fields (1-5 scale)
    solution_approach = models.IntegerField(default=0)
    coding_language = models.IntegerField(default=0)
    code_completeness = models.IntegerField(default=0)
    use_case_coverage = models.IntegerField(default=0)
    overall_rating = models.IntegerField(default=0)
    
    # Recommendation field
    RECOMMENDATION_CHOICES = [
        ('Qualified', 'Qualified'),
        ('Disqualified', 'Disqualified'),
        ('On Hold', 'On Hold'),
        ('To be Rescheduled', 'To be Rescheduled'),
        ('No Show', 'No Show'),
    ]
    recommend_to_hire = models.CharField(
        max_length=20, 
        choices=RECOMMENDATION_CHOICES, 
        blank=True, 
        null=True
    )
    
    # Additional comments
    additional_comments = models.TextField(blank=True, null=True)
    
    # Skills assessment (JSON field for flexibility)
    skills_assessment = models.JSONField(default=dict, blank=True)
    
    # Status tracking
    is_draft = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-submitted_at']
    
    def __str__(self):
        return f"Feedback for {self.interview_candidate.candidate_name} by {self.interviewer.first_name}"
    
    @property
    def average_rating(self):
        """Calculate average of all ratings (excluding 0s)"""
        ratings = [
            self.solution_approach, 
            self.coding_language, 
            self.code_completeness, 
            self.use_case_coverage, 
            self.overall_rating
        ]
        valid_ratings = [r for r in ratings if r > 0]
        return sum(valid_ratings) / len(valid_ratings) if valid_ratings else 0