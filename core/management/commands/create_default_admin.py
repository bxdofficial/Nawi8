from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = 'Create default admin user admin/admin123 if not present'

    def handle(self, *args, **kwargs):
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin','admin@example.com','admin123', role='admin')
            self.stdout.write(self.style.SUCCESS('Created admin/admin123'))
        else:
            self.stdout.write('Admin already exists')
