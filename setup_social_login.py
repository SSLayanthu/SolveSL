#!/usr/bin/env python3
"""
Quick setup script for SolveSL social login configuration.
This script helps you set up your environment variables and test the configuration.
"""

import os
import sys
from pathlib import Path

def create_env_file():
    """Create .env file from env.example if it doesn't exist."""
    env_example = Path('env.example')
    env_file = Path('.env')

    if not env_example.exists():
        print("❌ env.example file not found!")
        return False

    if env_file.exists():
        print("⚠️  .env file already exists. Skipping creation.")
        return True

    try:
        with open(env_example, 'r') as f:
            content = f.read()

        with open(env_file, 'w') as f:
            f.write(content)

        print("✅ Created .env file from env.example")
        print("📝 Please edit .env file with your actual API keys")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def check_env_variables():
    """Check if required environment variables are set."""
    required_vars = [
        'GOOGLE_CLIENT_ID',
        'GOOGLE_CLIENT_SECRET',
        'FACEBOOK_APP_ID',
        'FACEBOOK_APP_SECRET',
        'LINKEDIN_CLIENT_ID',
        'LINKEDIN_CLIENT_SECRET',
    ]

    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)

    if missing_vars:
        print("❌ Missing environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n📝 Please set these variables in your .env file")
        return False
    else:
        print("✅ All required environment variables are set")
        return True

def check_django_setup():
    """Check if Django is properly configured."""
    try:
        import django
        from django.conf import settings

        # Set Django settings
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'solvesl.settings')
        django.setup()

        # Check if social account providers are configured
        from allauth.socialaccount.providers.registry import registry
        providers = list(registry.get_list())

        if providers:
            print(f"✅ Django social account providers configured: {len(providers)} providers")
            for provider in providers:
                print(f"   - {provider.id}")
        else:
            print("⚠️  No social account providers configured")

        return True
    except Exception as e:
        print(f"❌ Django setup error: {e}")
        return False

def run_setup_command():
    """Run the Django management command to set up social applications."""
    try:
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'solvesl.settings')

        from django.core.management import execute_from_command_line
        execute_from_command_line(['manage.py', 'setup_social_apps'])
        return True
    except Exception as e:
        print(f"❌ Error running setup command: {e}")
        return False

def main():
    """Main setup function."""
    print("🚀 SolveSL Social Login Setup")
    print("=" * 40)

    # Step 1: Create .env file
    print("\n📁 Step 1: Creating environment file...")
    if not create_env_file():
        return

    # Step 2: Check environment variables
    print("\n🔍 Step 2: Checking environment variables...")
    if not check_env_variables():
        print("\n💡 To continue:")
        print("1. Edit the .env file with your API keys")
        print("2. Run this script again")
        return

    # Step 3: Check Django setup
    print("\n🐍 Step 3: Checking Django configuration...")
    if not check_django_setup():
        return

    # Step 4: Set up social applications
    print("\n⚙️  Step 4: Setting up social applications...")
    if run_setup_command():
        print("\n🎉 Setup completed successfully!")
        print("\n📋 Next steps:")
        print("1. Test social login at /accounts/login/")
        print("2. Check Django admin for social application details")
        print("3. Customize social login templates if needed")
    else:
        print("\n❌ Setup failed. Please check the error messages above.")

if __name__ == '__main__':
    main()
