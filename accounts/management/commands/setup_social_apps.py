from django.core.management.base import BaseCommand
from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp
from django.conf import settings
import os

class Command(BaseCommand):
    help = 'Set up social applications for OAuth providers using environment variables'

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force update existing social applications',
        )

    def handle(self, *args, **options):
        self.stdout.write('Setting up social applications...')

        # Ensure we have a site
        site, created = Site.objects.get_or_create(
            id=settings.SITE_ID,
            defaults={
                'domain': 'localhost:8000',
                'name': 'SolveSL Development'
            }
        )

        if created:
            self.stdout.write(f'Created site: {site}')
        else:
            self.stdout.write(f'Using existing site: {site}')

        # Google OAuth2
        google_client_id = os.getenv('GOOGLE_CLIENT_ID')
        google_client_secret = os.getenv('GOOGLE_CLIENT_SECRET')

        if google_client_id and google_client_secret:
            google_app, created = SocialApp.objects.get_or_create(
                provider='google',
                defaults={
                    'name': 'Google',
                    'client_id': google_client_id,
                    'secret': google_client_secret,
                }
            )

            if created:
                self.stdout.write(self.style.SUCCESS('✓ Created Google OAuth2 application'))
            elif options['force']:
                google_app.client_id = google_client_id
                google_app.secret = google_client_secret
                google_app.save()
                self.stdout.write(self.style.SUCCESS('✓ Updated Google OAuth2 application'))
            else:
                self.stdout.write(self.style.WARNING('⚠ Google OAuth2 application already exists (use --force to update)'))

            # Ensure the app is associated with the site
            google_app.sites.add(site)
        else:
            self.stdout.write(self.style.ERROR('✗ Google OAuth2 credentials not found in environment variables'))

        # Facebook OAuth2
        facebook_app_id = os.getenv('FACEBOOK_APP_ID')
        facebook_app_secret = os.getenv('FACEBOOK_APP_SECRET')

        if facebook_app_id and facebook_app_secret:
            facebook_app, created = SocialApp.objects.get_or_create(
                provider='facebook',
                defaults={
                    'name': 'Facebook',
                    'client_id': facebook_app_id,
                    'secret': facebook_app_secret,
                }
            )

            if created:
                self.stdout.write(self.style.SUCCESS('✓ Created Facebook OAuth2 application'))
            elif options['force']:
                facebook_app.client_id = facebook_app_id
                facebook_app.secret = facebook_app_secret
                facebook_app.save()
                self.stdout.write(self.style.SUCCESS('✓ Updated Facebook OAuth2 application'))
            else:
                self.stdout.write(self.style.WARNING('⚠ Facebook OAuth2 application already exists (use --force to update)'))

            # Ensure the app is associated with the site
            facebook_app.sites.add(site)
        else:
            self.stdout.write(self.style.ERROR('✗ Facebook OAuth2 credentials not found in environment variables'))

        # LinkedIn OAuth2
        linkedin_client_id = os.getenv('LINKEDIN_CLIENT_ID')
        linkedin_client_secret = os.getenv('LINKEDIN_CLIENT_SECRET')

        if linkedin_client_id and linkedin_client_secret:
            linkedin_app, created = SocialApp.objects.get_or_create(
                provider='linkedin',
                defaults={
                    'name': 'LinkedIn',
                    'client_id': linkedin_client_id,
                    'secret': linkedin_client_secret,
                }
            )

            if created:
                self.stdout.write(self.style.SUCCESS('✓ Created LinkedIn OAuth2 application'))
            elif options['force']:
                linkedin_app.client_id = linkedin_client_id
                linkedin_app.secret = linkedin_client_secret
                linkedin_app.save()
                self.stdout.write(self.style.SUCCESS('✓ Updated LinkedIn OAuth2 application'))
            else:
                self.stdout.write(self.style.WARNING('⚠ LinkedIn OAuth2 application already exists (use --force to update)'))

            # Ensure the app is associated with the site
            linkedin_app.sites.add(site)
        else:
            self.stdout.write(self.style.ERROR('✗ LinkedIn OAuth2 credentials not found in environment variables'))

        self.stdout.write(self.style.SUCCESS('\nSocial applications setup completed!'))
        self.stdout.write('\nNext steps:')
        self.stdout.write('1. Ensure your .env file contains the required API keys')
        self.stdout.write('2. Test social login at /accounts/login/')
        self.stdout.write('3. Check Django admin for social application details')
