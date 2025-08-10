from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    # Authentication
    path('signup/', views.signup, name='signup'),
    path('activate/<uidb64>/<token>/', views.activate_account, name='activate_account'),
    path('password-reset/', views.password_reset_request, name='password_reset_request'),
    
    # Profile management
    path('profile-completion/<int:user_id>/', views.profile_completion, name='profile_completion'),
    path('phone-verification/<int:user_id>/', views.phone_verification, name='phone_verification'),
    path('profile/', views.profile_view, name='profile_view'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    
    # Account settings
    path('password-change/', views.password_change, name='password_change'),
    path('two-factor-setup/', views.two_factor_setup, name='two_factor_setup'),
    path('account-delete/', views.account_delete, name='account_delete'),
    
    # Dashboard
    path('dashboard/', views.user_dashboard, name='dashboard'),
    
    # Social login callback
    path('social-callback/', views.social_login_callback, name='social_callback'),
]
