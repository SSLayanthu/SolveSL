from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator


class UserManager(BaseUserManager):
    def create_user(self, email, user_type='public', password=None, **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, user_type=user_type, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, user_type='admin', password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_verified', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(email, user_type, password, **extra_fields)


class User(AbstractUser):
    """
    Custom User model for SolveSL platform with different user types
    """
    USER_TYPE_CHOICES = [
        ('public', _('Public User')),
        ('researcher', _('Researcher')),
        ('institution', _('Institution')),
        ('solution_provider', _('Solution Provider')),
        ('admin', _('Administrator')),
    ]
    
    # Remove username field as we're using email
    username = None
    
    # Required fields
    email = models.EmailField(_('email address'), unique=True)
    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPE_CHOICES,
        default='public',
        help_text=_('Type of user account')
    )
    
    # Verification fields
    is_verified = models.BooleanField(default=False, help_text=_('Email verification status'))
    two_factor_enabled = models.BooleanField(default=False, help_text=_('2FA enabled status'))
    
    # Additional fields
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message=_("Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed.")
    )
    phone_number = models.CharField(validators=[phone_regex], max_length=17, blank=True)
    
    # Institution-specific fields
    institution_name = models.CharField(max_length=200, blank=True)
    institution_type = models.CharField(max_length=100, blank=True)
    institution_website = models.URLField(blank=True)
    
    # Professional fields
    expertise_areas = models.JSONField(default=list, blank=True)
    years_experience = models.PositiveIntegerField(default=0)
    certifications = models.JSONField(default=list, blank=True)
    
    # Privacy and preferences
    is_anonymous_submissions_allowed = models.BooleanField(default=True)
    email_notifications_enabled = models.BooleanField(default=True)
    public_profile_visible = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_login_ip = models.GenericIPAddressField(blank=True, null=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['user_type']
    
    objects = UserManager()
    
    class Meta:
        verbose_name = _('user')
        verbose_name_plural = _('users')
        ordering = ['-date_joined']
    
    def __str__(self):
        return self.email
    
    def get_full_name(self):
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        return self.email
    
    def get_user_type_display_name(self):
        return dict(self.USER_TYPE_CHOICES)[self.user_type]
    
    @property
    def is_institution_user(self):
        return self.user_type == 'institution'
    
    @property
    def is_researcher(self):
        return self.user_type == 'researcher'
    
    @property
    def is_solution_provider(self):
        return self.user_type == 'solution_provider'
    
    @property
    def can_submit_challenges(self):
        return self.user_type in ['public', 'researcher', 'institution']
    
    @property
    def can_submit_solutions(self):
        return self.user_type in ['researcher', 'solution_provider']
    
    @property
    def can_manage_projects(self):
        return self.user_type in ['institution', 'solution_provider', 'admin']


class UserVerification(models.Model):
    """
    Model to track user verification processes
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='verification')
    email_verified = models.BooleanField(default=False)
    email_verification_token = models.CharField(max_length=100, blank=True)
    email_verification_sent_at = models.DateTimeField(null=True, blank=True)
    
    # Phone verification
    phone_verified = models.BooleanField(default=False)
    phone_verification_code = models.CharField(max_length=6, blank=True)
    phone_verification_sent_at = models.DateTimeField(null=True, blank=True)
    
    # Document verification (for institutions)
    documents_verified = models.BooleanField(default=False)
    documents_submitted_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Verification for {self.user.email}"
    
    @property
    def is_fully_verified(self):
        if self.user.user_type == 'institution':
            return all([self.email_verified, self.phone_verified, self.documents_verified])
        return all([self.email_verified, self.phone_verified])


class UserSession(models.Model):
    """
    Track user sessions for security and analytics
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')
    session_key = models.CharField(max_length=40)
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    last_activity = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-last_activity']
    
    def __str__(self):
        return f"Session {self.session_key} for {self.user.email}"
