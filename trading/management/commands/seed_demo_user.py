from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

DEMO_USERNAME = 'testuser'
DEMO_PASSWORD = 'password123'


class Command(BaseCommand):
    help = 'Create the public demo account (testuser) if it does not exist yet.'

    def handle(self, *args, **options):
        User = get_user_model()
        if User.objects.filter(username=DEMO_USERNAME).exists():
            self.stdout.write('Demo user already exists, nothing to do.')
            return

        User.objects.create_user(username=DEMO_USERNAME, password=DEMO_PASSWORD)
        self.stdout.write(self.style.SUCCESS(f'Created demo user "{DEMO_USERNAME}".'))
