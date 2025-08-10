from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, UserVerification, UserSession


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Admin interface for custom User model"""
    
    list_display = ('email', 'user_type', 'first_name', 'last_name', 'is_verified', 'two_factor_enabled', 'is_active', 'date_joined')
    list_filter = ('user_type', 'is_verified', 'two_factor_enabled', 'is_active', 'date_joined', 'created_at')
    search_fields = ('email', 'first_name', 'last_name', 'institution_name')
    ordering = ('-date_joined',)
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        (_('Personal info'), {
            'fields': (
                'first_name', 'last_name', 'user_type', 'phone_number',
                'institution_name', 'institution_type', 'institution_website'
            )
        }),
        (_('Professional info'), {
            'fields': (
                'expertise_areas', 'years_experience', 'certifications'
            )
        }),
        (_('Permissions'), {
            'fields': (
                'is_active', 'is_staff', 'is_superuser', 'is_verified',
                'two_factor_enabled', 'is_anonymous_submissions_allowed',
                'email_notifications_enabled', 'public_profile_visible',
                'groups', 'user_permissions'
            ),
        }),
        (_('Important dates'), {'fields': ('last_login', 'date_joined', 'created_at', 'updated_at')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'user_type'),
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at', 'last_login_ip')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('verification')


@admin.register(UserVerification)
class UserVerificationAdmin(admin.ModelAdmin):
    """Admin interface for UserVerification model"""
    
    list_display = ('user', 'email_verified', 'phone_verified', 'documents_verified', 'is_fully_verified')
    list_filter = ('email_verified', 'phone_verified', 'documents_verified', 'created_at')
    search_fields = ('user__email', 'user__first_name', 'user__last_name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        (None, {'fields': ('user',)}),
        (_('Email Verification'), {
            'fields': ('email_verified', 'email_verification_token', 'email_verification_sent_at')
        }),
        (_('Phone Verification'), {
            'fields': ('phone_verified', 'phone_verification_code', 'phone_verification_sent_at')
        }),
        (_('Document Verification'), {
            'fields': ('documents_verified', 'documents_submitted_at')
        }),
        (_('Timestamps'), {'fields': ('created_at', 'updated_at')}),
    )


@admin.register(UserSession)
class UserSessionAdmin(admin.ModelAdmin):
    """Admin interface for UserSession model"""
    
    list_display = ('user', 'ip_address', 'created_at', 'last_activity', 'is_active')
    list_filter = ('is_active', 'created_at', 'last_activity')
    search_fields = ('user__email', 'ip_address', 'session_key')
    readonly_fields = ('created_at', 'last_activity')
    
    fieldsets = (
        (None, {'fields': ('user', 'session_key', 'ip_address', 'user_agent')}),
        (_('Status'), {'fields': ('is_active',)}),
        (_('Timestamps'), {'fields': ('created_at', 'last_activity')}),
    )
