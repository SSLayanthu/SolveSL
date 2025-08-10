from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator
from .models import User, UserVerification


class CustomUserCreationForm(UserCreationForm):
    """Custom user creation form with user type selection"""
    
    user_type = forms.ChoiceField(
        choices=User.USER_TYPE_CHOICES,
        label=_('Account Type'),
        help_text=_('Select the type of account you want to create'),
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    email = forms.EmailField(
        label=_('Email Address'),
        max_length=254,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address'
        })
    )
    
    first_name = forms.CharField(
        label=_('First Name'),
        max_length=30,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your first name'
        })
    )
    
    last_name = forms.CharField(
        label=_('Last Name'),
        max_length=30,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your last name'
        })
    )
    
    password1 = forms.CharField(
        label=_('Password'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password'
        })
    )
    
    password2 = forms.CharField(
        label=_('Confirm Password'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm your password'
        })
    )
    
    terms_accepted = forms.BooleanField(
        label=_('I accept the Terms and Conditions and Privacy Policy'),
        required=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'user_type', 'password1', 'password2')
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(_('A user with this email already exists.'))
        return email
    
    def clean_terms_accepted(self):
        terms_accepted = self.cleaned_data.get('terms_accepted')
        if not terms_accepted:
            raise forms.ValidationError(_('You must accept the terms and conditions to continue.'))
        return terms_accepted


class CustomAuthenticationForm(AuthenticationForm):
    """Custom authentication form"""
    
    username = forms.EmailField(
        label=_('Email Address'),
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address'
        })
    )
    
    password = forms.CharField(
        label=_('Password'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password'
        })
    )
    
    remember_me = forms.BooleanField(
        label=_('Remember me'),
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )


class ProfileCompletionForm(forms.ModelForm):
    """Form for completing user profile after registration"""
    
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message=_("Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed.")
    )
    
    phone_number = forms.CharField(
        validators=[phone_regex],
        max_length=17,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+94 71 123 4567'
        })
    )
    
    expertise_areas = forms.CharField(
        label=_('Areas of Expertise'),
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Enter your areas of expertise (comma-separated)'
        }),
        help_text=_('Enter your areas of expertise, separated by commas')
    )
    
    years_experience = forms.IntegerField(
        label=_('Years of Experience'),
        min_value=0,
        max_value=50,
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0'
        })
    )
    
    class Meta:
        model = User
        fields = ('phone_number', 'expertise_areas', 'years_experience')
    
    def clean_expertise_areas(self):
        expertise = self.cleaned_data.get('expertise_areas')
        if expertise:
            # Convert comma-separated string to list
            areas = [area.strip() for area in expertise.split(',') if area.strip()]
            return areas
        return []


class InstitutionProfileForm(forms.ModelForm):
    """Form for institution-specific profile information"""
    
    institution_name = forms.CharField(
        label=_('Institution Name'),
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your institution name'
        })
    )
    
    institution_type = forms.ChoiceField(
        choices=[
            ('', 'Select institution type'),
            ('university', 'University'),
            ('research_institute', 'Research Institute'),
            ('government', 'Government Agency'),
            ('ngo', 'Non-Governmental Organization'),
            ('private_company', 'Private Company'),
            ('startup', 'Startup'),
            ('other', 'Other')
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    institution_website = forms.URLField(
        label=_('Institution Website'),
        required=False,
        widget=forms.URLInput(attrs={
            'class': 'form-control',
            'placeholder': 'https://www.example.com'
        })
    )
    
    class Meta:
        model = User
        fields = ('institution_name', 'institution_type', 'institution_website')


class PhoneVerificationForm(forms.Form):
    """Form for phone verification"""
    
    phone_number = forms.CharField(
        label=_('Phone Number'),
        max_length=17,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+94 71 123 4567'
        })
    )
    
    verification_code = forms.CharField(
        label=_('Verification Code'),
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter 6-digit code'
        })
    )


class PasswordResetRequestForm(forms.Form):
    """Form for requesting password reset"""
    
    email = forms.EmailField(
        label=_('Email Address'),
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address'
        })
    )


class PasswordChangeForm(forms.Form):
    """Form for changing password"""
    
    current_password = forms.CharField(
        label=_('Current Password'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your current password'
        })
    )
    
    new_password1 = forms.CharField(
        label=_('New Password'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your new password'
        })
    )
    
    new_password2 = forms.CharField(
        label=_('Confirm New Password'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm your new password'
        })
    )
    
    def clean(self):
        cleaned_data = super().clean()
        new_password1 = cleaned_data.get('new_password1')
        new_password2 = cleaned_data.get('new_password2')
        
        if new_password1 and new_password2:
            if new_password1 != new_password2:
                raise forms.ValidationError(_('New passwords do not match.'))
        
        return cleaned_data


class TwoFactorSetupForm(forms.Form):
    """Form for setting up two-factor authentication"""
    
    enable_2fa = forms.BooleanField(
        label=_('Enable Two-Factor Authentication'),
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        help_text=_('Add an extra layer of security to your account')
    )
    
    backup_codes = forms.CharField(
        label=_('Backup Codes'),
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'readonly': True
        }),
        help_text=_('Save these backup codes in a secure location')
    )
