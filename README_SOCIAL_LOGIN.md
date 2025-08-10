# Social Login Setup - Quick Start Guide

This guide provides quick setup instructions for enabling social login (Google, Facebook, LinkedIn) in your SolveSL project.

## 🚀 Quick Setup

### 1. Automatic Setup (Recommended)
Run the setup script to automatically configure everything:
```bash
python setup_social_login.py
```

### 2. Manual Setup
If you prefer manual setup, follow these steps:

#### Step 1: Create Environment File
```bash
cp env.example .env
```

#### Step 2: Get API Keys
- **Google**: [Google Cloud Console](https://console.cloud.google.com/)
- **Facebook**: [Facebook Developers](https://developers.facebook.com/)
- **LinkedIn**: [LinkedIn Developers](https://www.linkedin.com/developers/)

#### Step 3: Update .env File
Edit `.env` with your actual API keys:
```bash
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
FACEBOOK_APP_ID=your-facebook-app-id
FACEBOOK_APP_SECRET=your-facebook-app-secret
LINKEDIN_CLIENT_ID=your-linkedin-client-id
LINKEDIN_CLIENT_SECRET=your-linkedin-client-secret
```

#### Step 4: Run Django Command
```bash
python manage.py setup_social_apps
```

## 🔧 Configuration Details

### Environment Variables
| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_CLIENT_ID` | Google OAuth2 Client ID | Yes |
| `GOOGLE_CLIENT_SECRET` | Google OAuth2 Client Secret | Yes |
| `FACEBOOK_APP_ID` | Facebook App ID | Yes |
| `FACEBOOK_APP_SECRET` | Facebook App Secret | Yes |
| `LINKEDIN_CLIENT_ID` | LinkedIn Client ID | Yes |
| `LINKEDIN_CLIENT_SECRET` | LinkedIn Client Secret | Yes |

### OAuth Redirect URIs
Add these redirect URIs to your OAuth applications:

**Development:**
- `http://localhost:8000/accounts/google/login/callback/`
- `http://localhost:8000/accounts/facebook/login/callback/`
- `http://localhost:8000/accounts/linkedin/login/callback/`

**Production:**
- `https://yourdomain.com/accounts/google/login/callback/`
- `https://yourdomain.com/accounts/facebook/login/callback/`
- `https://yourdomain.com/accounts/linkedin/login/callback/`

## 🧪 Testing

### 1. Start Django Server
```bash
python manage.py runserver
```

### 2. Test Social Login
- Go to: `http://localhost:8000/accounts/login/`
- Click on social login buttons
- Complete the OAuth flow

### 3. Check Admin Panel
- Go to: `http://localhost:8000/admin/`
- Navigate to "Social Applications" under "Social Accounts"
- Verify your OAuth applications are configured

## 🐛 Troubleshooting

### Common Issues

#### "Invalid redirect URI"
- Ensure redirect URIs match exactly (including trailing slashes)
- Check protocol (http vs https)
- Verify domain names

#### "App not configured for OAuth"
- Facebook: Add "Facebook Login" product to your app
- Ensure app is in "Live" mode (not development)

#### "Invalid client ID"
- Check environment variables are set correctly
- Restart Django server after making changes
- Verify .env file is being loaded

#### "Social application not found"
- Run `python manage.py setup_social_apps`
- Check Django admin for social applications
- Ensure site is configured correctly

### Debug Mode
Enable debug logging in Django settings:
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'allauth': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

## 📱 Customization

### Social Login Templates
Customize the appearance by overriding allauth templates:
- `templates/socialaccount/login.html`
- `templates/socialaccount/signup.html`
- `templates/socialaccount/connections.html`

### User Profile Integration
The custom adapter automatically:
- Sets user type to 'solution_provider'
- Marks email as verified
- Redirects to profile completion
- Creates verification records

### Custom Scopes
Modify scopes in `settings.py`:
```python
SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': [
            'profile',
            'email',
            'https://www.googleapis.com/auth/user.birthday.read',
        ],
    }
}
```

## 🔒 Security Considerations

### Production Checklist
- [ ] Use HTTPS (required by OAuth providers)
- [ ] Set strong, unique secrets for each provider
- [ ] Regularly rotate OAuth secrets
- [ ] Monitor OAuth app usage and logs
- [ ] Implement rate limiting
- [ ] Set up proper error handling

### Environment Security
- Never commit `.env` file to version control
- Use different secrets for development and production
- Regularly audit OAuth app permissions
- Monitor for suspicious login attempts

## 📚 Additional Resources

- [Django Allauth Documentation](https://django-allauth.readthedocs.io/)
- [Google OAuth2 Guide](https://developers.google.com/identity/protocols/oauth2)
- [Facebook Login Documentation](https://developers.facebook.com/docs/facebook-login/)
- [LinkedIn OAuth2 Guide](https://developer.linkedin.com/docs/oauth2)

## 🆘 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify your OAuth app configurations
3. Check Django logs for detailed error messages
4. Ensure all environment variables are set correctly
5. Test with a simple OAuth flow first

## 🎯 Next Steps

After successful setup:
1. Test the complete authentication flow
2. Customize social login templates
3. Implement additional security measures
4. Set up monitoring and logging
5. Configure production environment
