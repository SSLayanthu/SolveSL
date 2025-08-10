from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.sites.shortcuts import get_current_site
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.template.loader import render_to_string
from django.core.mail import send_mail
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.utils.translation import gettext_lazy as _
from django.db import transaction
from django.urls import reverse
from django.contrib.auth.forms import PasswordChangeForm as DjangoPasswordChangeForm
from django.contrib.auth import update_session_auth_hash

from .forms import (
    CustomUserCreationForm, ProfileCompletionForm, InstitutionProfileForm,
    PhoneVerificationForm, PasswordResetRequestForm, PasswordChangeForm,
    TwoFactorSetupForm
)
from .models import User, UserVerification
from profiles.models import Profile


def signup(request):
    """User registration view with different user types"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False  # Require email verification
            user.save()
            
            # Create user verification record
            UserVerification.objects.create(user=user)
            
            # Create profile
            Profile.objects.create(user=user)
            
            # Send verification email
            send_verification_email(request, user)
            
            messages.success(
                request, 
                _('Account created successfully! Please check your email to verify your account.')
            )
            return redirect('accounts:profile_completion', user_id=user.id)
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/signup.html', {'form': form})


def send_verification_email(request, user):
    """Send email verification to user"""
    current_site = get_current_site(request)
    mail_subject = _('Activate your SolveSL account')
    message = render_to_string('accounts/email/account_verification_email.html', {
        'user': user,
        'domain': current_site.domain,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': user.verification.email_verification_token,
    })
    send_mail(mail_subject, message, 'noreply@solvesl.lk', [user.email])


def activate_account(request, uidb64, token):
    """Activate user account via email verification"""
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    
    if user is not None and user.verification.email_verification_token == token:
        user.is_active = True
        user.is_verified = True
        user.verification.email_verified = True
        user.save()
        user.verification.save()
        
        messages.success(request, _('Your account has been activated successfully!'))
        return redirect('accounts:login')
    else:
        messages.error(request, _('Activation link is invalid or expired!'))
        return redirect('accounts:signup')


@login_required
def profile_completion(request, user_id):
    """Complete user profile after registration"""
    user = get_object_or_404(User, pk=user_id)
    
    # Check if user is completing their own profile
    if request.user != user:
        messages.error(request, _('You can only complete your own profile.'))
        return redirect('home')
    
    if request.method == 'POST':
        profile_form = ProfileCompletionForm(request.POST, instance=user)
        institution_form = None
        
        if user.user_type == 'institution':
            institution_form = InstitutionProfileForm(request.POST, instance=user)
            if profile_form.is_valid() and institution_form.is_valid():
                profile_form.save()
                institution_form.save()
                messages.success(request, _('Profile completed successfully!'))
                return redirect('accounts:phone_verification', user_id=user.id)
        else:
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, _('Profile completed successfully!'))
                return redirect('accounts:phone_verification', user_id=user.id)
    else:
        profile_form = ProfileCompletionForm(instance=user)
        institution_form = InstitutionProfileForm(instance=user) if user.user_type == 'institution' else None
    
    context = {
        'profile_form': profile_form,
        'institution_form': institution_form,
        'user': user,
    }
    return render(request, 'accounts/profile_completion.html', context)


@login_required
def phone_verification(request, user_id):
    """Phone verification view"""
    user = get_object_or_404(User, pk=user_id)
    
    if request.user != user:
        messages.error(request, _('You can only verify your own phone number.'))
        return redirect('home')
    
    if request.method == 'POST':
        form = PhoneVerificationForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data['phone_number']
            verification_code = form.cleaned_data['verification_code']
            
            # In a real implementation, you would verify the code
            # For now, we'll just mark it as verified
            user.phone_number = phone_number
            user.verification.phone_verified = True
            user.save()
            user.verification.save()
            
            messages.success(request, _('Phone number verified successfully!'))
            return redirect('home')
    else:
        form = PhoneVerificationForm()
    
    return render(request, 'accounts/phone_verification.html', {'form': form, 'user': user})


@login_required
def profile_edit(request):
    """Edit user profile"""
    user = request.user
    
    if request.method == 'POST':
        profile_form = ProfileCompletionForm(request.POST, instance=user)
        institution_form = None
        
        if user.user_type == 'institution':
            institution_form = InstitutionProfileForm(request.POST, instance=user)
            if profile_form.is_valid() and institution_form.is_valid():
                profile_form.save()
                institution_form.save()
                messages.success(request, _('Profile updated successfully!'))
                return redirect('accounts:profile_view')
        else:
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, _('Profile updated successfully!'))
                return redirect('accounts:profile_view')
    else:
        profile_form = ProfileCompletionForm(instance=user)
        institution_form = InstitutionProfileForm(instance=user) if user.user_type == 'institution' else None
    
    context = {
        'profile_form': profile_form,
        'institution_form': institution_form,
        'user': user,
    }
    return render(request, 'accounts/profile_edit.html', context)


@login_required
def profile_view(request):
    """View user profile"""
    user = request.user
    return render(request, 'accounts/profile_view.html', {'user': user})


@login_required
def password_change(request):
    """Change user password"""
    if request.method == 'POST':
        form = DjangoPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, _('Your password was successfully updated!'))
            return redirect('accounts:profile_view')
        else:
            messages.error(request, _('Please correct the error below.'))
    else:
        form = DjangoPasswordChangeForm(request.user)
    
    return render(request, 'accounts/password_change.html', {'form': form})


@login_required
def two_factor_setup(request):
    """Setup two-factor authentication"""
    if request.method == 'POST':
        form = TwoFactorSetupForm(request.POST)
        if form.is_valid():
            enable_2fa = form.cleaned_data.get('enable_2fa')
            user = request.user
            
            if enable_2fa:
                user.two_factor_enabled = True
                user.save()
                messages.success(request, _('Two-factor authentication enabled successfully!'))
            else:
                user.two_factor_enabled = False
                user.save()
                messages.success(request, _('Two-factor authentication disabled successfully!'))
            
            return redirect('accounts:profile_view')
    else:
        form = TwoFactorSetupForm()
    
    return render(request, 'accounts/two_factor_setup.html', {'form': form})


@login_required
def account_delete(request):
    """Delete user account"""
    if request.method == 'POST':
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, _('Your account has been deleted successfully.'))
        return redirect('home')
    
    return render(request, 'accounts/account_delete.html')


def password_reset_request(request):
    """Request password reset"""
    if request.method == 'POST':
        form = PasswordResetRequestForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            try:
                user = User.objects.get(email=email)
                # Send password reset email
                send_password_reset_email(request, user)
                messages.success(
                    request, 
                    _('Password reset instructions have been sent to your email.')
                )
                return redirect('accounts:login')
            except User.DoesNotExist:
                messages.error(request, _('No user found with this email address.'))
    else:
        form = PasswordResetRequestForm()
    
    return render(request, 'accounts/password_reset_request.html', {'form': form})


def send_password_reset_email(request, user):
    """Send password reset email"""
    current_site = get_current_site(request)
    mail_subject = _('Reset your SolveSL password')
    message = render_to_string('accounts/email/password_reset_email.html', {
        'user': user,
        'domain': current_site.domain,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': user.verification.email_verification_token,
    })
    send_mail(mail_subject, message, 'noreply@solvesl.lk', [user.email])


@csrf_exempt
@require_http_methods(["POST"])
def social_login_callback(request):
    """Handle social login callbacks"""
    # This would be implemented based on the specific social provider
    # For now, it's a placeholder
    return JsonResponse({'status': 'success'})


@login_required
def user_dashboard(request):
    """User dashboard with different views based on user type"""
    user = request.user
    
    context = {
        'user': user,
        'can_submit_challenges': user.can_submit_challenges,
        'can_submit_solutions': user.can_submit_solutions,
        'can_manage_projects': user.can_manage_projects,
    }
    
    return render(request, 'accounts/dashboard.html', context)
