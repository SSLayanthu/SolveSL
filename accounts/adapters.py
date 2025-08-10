from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from allauth.socialaccount.models import SocialAccount
from allauth.account.utils import perform_login
from allauth.utils import get_user_model
from django.contrib.auth import get_user_model
from django.shortcuts import redirect
from django.urls import reverse
from django.contrib import messages

User = get_user_model()

class SolveSLSocialAccountAdapter(DefaultSocialAccountAdapter):
    """
    Custom social account adapter for SolveSL platform.
    Handles user creation and profile completion for social login users.
    """
    
    def pre_social_login(self, request, sociallogin):
        """
        Invoked just after a user successfully authenticates via a
        social provider, but before the login is actually processed.
        """
        # Check if user already exists
        if sociallogin.is_existing:
            return
        
        # Check if we have an email to work with
        if not sociallogin.account.extra_data.get('email'):
            messages.error(request, 'Email is required for social login. Please try again.')
            return
        
        # Check if user with this email already exists
        try:
            user = User.objects.get(email=sociallogin.account.extra_data['email'])
            # User exists, link accounts
            sociallogin.connect(request, user)
            # Redirect to profile completion if needed
            if not user.profile_completed:
                return redirect('profile_completion')
        except User.DoesNotExist:
            # User doesn't exist, will be created in save_user
            pass
    
    def save_user(self, request, sociallogin, form=None):
        """
        This is called when saving the user via allauth registration.
        We override this to set up the user properly for SolveSL.
        """
        user = super().save_user(request, sociallogin, form)
        
        # Extract user data from social account
        extra_data = sociallogin.account.extra_data
        
        # Set user type based on email domain or other criteria
        # You can customize this logic based on your requirements
        email_domain = user.email.split('@')[1].lower() if '@' in user.email else ''
        
        # Default to solution_provider, can be changed later
        user.user_type = 'solution_provider'
        
        # Set basic profile information
        if extra_data.get('first_name'):
            user.first_name = extra_data['first_name']
        if extra_data.get('last_name'):
            user.last_name = extra_data['last_name']
        
        # Mark email as verified since it comes from a trusted provider
        user.email_verified = True
        
        # Mark profile as incomplete to trigger completion flow
        user.profile_completed = False
        
        # Set a temporary password (user won't need it for social login)
        user.set_unusable_password()
        
        # Save the user
        user.save()
        
        # Create user verification record
        from accounts.models import UserVerification
        verification, created = UserVerification.objects.get_or_create(
            user=user,
            defaults={
                'email_verified': True,
                'phone_verified': False,
                'documents_verified': False,
            }
        )
        
        # Update email verification status
        verification.email_verified = True
        verification.save()
        
        return user
    
    def populate_user(self, request, sociallogin, data):
        """
        Populate user data from social account.
        """
        user = super().populate_user(request, sociallogin, data)
        
        # Set username to email if not provided
        if not user.username:
            user.username = data.get('email', '')
        
        # Ensure email is set
        if not user.email:
            user.email = data.get('email', '')
        
        return user
    
    def is_open_for_signup(self, request, sociallogin):
        """
        Whether to allow social signup.
        """
        return True
    
    def get_connect_redirect_url(self, request, socialaccount):
        """
        Returns the default URL to redirect to after successfully
        connecting a social account.
        """
        return reverse('profile_completion')
    
    def get_signup_redirect_url(self, request, socialaccount):
        """
        Returns the default URL to redirect to after successfully
        signing up via a social account.
        """
        return reverse('profile_completion')
    
    def get_login_redirect_url(self, request, socialaccount):
        """
        Returns the default URL to redirect to after successfully
        logging in via a social account.
        """
        # If profile is incomplete, redirect to completion
        if not socialaccount.user.profile_completed:
            return reverse('profile_completion')
        # Otherwise, redirect to dashboard
        return reverse('user_dashboard')
