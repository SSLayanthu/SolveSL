# Social Login Setup Guide for SolveSL

This guide will help you set up social login providers (Google, Facebook, LinkedIn) for the SolveSL platform.

## Prerequisites

- Django project with `django-allauth` installed
- Access to Google Cloud Console, Facebook Developers, and LinkedIn Developers
- Domain name (for production) or localhost (for development)

## 1. Google OAuth2 Setup

### Step 1: Create Google Cloud Project
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Google+ API and Google OAuth2 API

### Step 2: Configure OAuth Consent Screen
1. Go to "APIs & Services" > "OAuth consent screen"
2. Choose "External" user type
3. Fill in the required information:
   - App name: SolveSL
   - User support email: your-email@domain.com
   - Developer contact information: your-email@domain.com
4. Add scopes: `email`, `profile`, `openid`
5. Add test users if needed

### Step 3: Create OAuth2 Credentials
1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth 2.0 Client IDs"
3. Choose "Web application"
4. Add authorized redirect URIs:
   - Development: `http://localhost:8000/accounts/google/login/callback/`
   - Production: `https://yourdomain.com/accounts/google/login/callback/`
5. Copy the Client ID and Client Secret

### Step 4: Update Environment Variables
Add to your `.env` file:
```bash
GOOGLE_CLIENT_ID=your-google-client-id-here
GOOGLE_CLIENT_SECRET=your-google-client-secret-here
```

## 2. Facebook OAuth2 Setup

### Step 1: Create Facebook App
1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click "Create App"
3. Choose "Consumer" app type
4. Fill in app details:
   - App name: SolveSL
   - Contact email: your-email@domain.com

### Step 2: Configure Facebook Login
1. Add "Facebook Login" product to your app
2. Go to "Facebook Login" > "Settings"
3. Add Valid OAuth Redirect URIs:
   - Development: `http://localhost:8000/accounts/facebook/login/callback/`
   - Production: `https://yourdomain.com/accounts/facebook/login/callback/`
4. Save changes

### Step 3: Get App Credentials
1. Go to "Settings" > "Basic"
2. Copy the App ID and App Secret
3. Note: App Secret is hidden by default, click "Show" to reveal it

### Step 4: Update Environment Variables
Add to your `.env` file:
```bash
FACEBOOK_APP_ID=your-facebook-app-id-here
FACEBOOK_APP_SECRET=your-facebook-app-secret-here
```

## 3. LinkedIn OAuth2 Setup

### Step 1: Create LinkedIn App
1. Go to [LinkedIn Developers](https://www.linkedin.com/developers/)
2. Click "Create App"
3. Fill in app details:
   - App name: SolveSL
   - LinkedIn Page: your company page
   - App logo: upload your logo

### Step 2: Configure OAuth2 Settings
1. Go to "Auth" tab
2. Add redirect URLs:
   - Development: `http://localhost:8000/accounts/linkedin/login/callback/`
   - Production: `https://yourdomain.com/accounts/linkedin/login/callback/`
3. Request these scopes:
   - `r_basicprofile` (Basic profile info)
   - `r_emailaddress` (Email address)

### Step 3: Get App Credentials
1. Go to "Auth" tab
2. Copy the Client ID and Client Secret

### Step 4: Update Environment Variables
Add to your `.env` file:
```bash
LINKEDIN_CLIENT_ID=your-linkedin-client-id-here
LINKEDIN_CLIENT_SECRET=your-linkedin-client-secret-here
```

## 4. Environment Configuration

### Create .env File
Copy the `env.example` file to `.env` and fill in your actual values:

```bash
# Copy the example file
cp env.example .env

# Edit with your actual values
nano .env
```

### Required Variables
```bash
# Social Login
GOOGLE_CLIENT_ID=your-actual-google-client-id
GOOGLE_CLIENT_SECRET=your-actual-google-client-secret
FACEBOOK_APP_ID=your-actual-facebook-app-id
FACEBOOK_APP_SECRET=your-actual-facebook-app-secret
LINKEDIN_CLIENT_ID=your-actual-linkedin-client-id
LINKEDIN_CLIENT_SECRET=your-actual-linkedin-client-secret

# Django
SECRET_KEY=your-actual-django-secret-key
```

## 5. Database Setup

### Create Social Applications
After setting up your environment, create the social applications in Django admin:

1. Run migrations:
```bash
python manage.py migrate
```

2. Create superuser:
```bash
python manage.py createsuperuser
```

3. Go to Django admin: `http://localhost:8000/admin/`
4. Navigate to "Social Applications" under "Social Accounts"
5. Add each provider:
   - **Google**: Use your Google Client ID and Secret
   - **Facebook**: Use your Facebook App ID and Secret
   - **LinkedIn**: Use your LinkedIn Client ID and Secret

### Example Social Application Entry
```
Provider: Google
Name: Google
Client ID: your-google-client-id
Secret Key: your-google-client-secret
```

## 6. Testing Social Login

### Development Testing
1. Start your Django server: `python manage.py runserver`
2. Go to: `http://localhost:8000/accounts/login/`
3. Click on the social login buttons
4. Test the OAuth flow

### Common Issues & Solutions

#### Issue: "Invalid redirect URI"
- **Solution**: Ensure the redirect URI in your OAuth app matches exactly with what Django generates
- Check for trailing slashes and protocol (http vs https)

#### Issue: "App not configured for OAuth"
- **Solution**: Make sure you've added the OAuth product to your Facebook app
- Verify the app is in "Live" mode (not development)

#### Issue: "Invalid client ID"
- **Solution**: Double-check your environment variables
- Ensure the `.env` file is being loaded correctly
- Restart your Django server after making changes

## 7. Production Considerations

### HTTPS Requirement
- Social login providers require HTTPS in production
- Set up SSL certificates for your domain
- Update `ACCOUNT_DEFAULT_HTTP_PROTOCOL = 'https'` in settings

### Domain Verification
- Some providers require domain verification
- Add your production domain to the allowed domains in your OAuth app settings

### Rate Limiting
- Be aware of API rate limits for each provider
- Implement proper error handling for rate limit exceeded errors

### Security Best Practices
- Never commit your `.env` file to version control
- Use strong, unique secrets for each provider
- Regularly rotate your OAuth secrets
- Monitor your OAuth app usage and logs

## 8. Additional Configuration

### Custom User Model Integration
The social login is configured to work with the custom User model. Ensure your social account adapter handles:
- User type assignment (solution_provider, institution, etc.)
- Profile completion workflow
- Email verification requirements

### Custom Scopes
You can modify the scopes in `settings.py` to request additional permissions:
```python
SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': [
            'profile',
            'email',
            'https://www.googleapis.com/auth/user.birthday.read',  # Additional scope
        ],
    }
}
```

## Support

If you encounter issues:
1. Check the Django allauth documentation
2. Verify your OAuth app configurations
3. Check Django logs for detailed error messages
4. Ensure all environment variables are set correctly

## Next Steps

After setting up social login:
1. Test the complete authentication flow
2. Customize the social login templates if needed
3. Implement additional security measures (2FA, etc.)
4. Set up monitoring and logging for production use
