from django.core.management.base import BaseCommand
from django.conf import settings
from accounts.models import User
from orders.models import Order, OrderItem
import json
from pathlib import Path

class Command(BaseCommand):
    help = 'Restore minimal customers from data/customers/customers.json'

    def handle(self, *args, **options):
        base = Path(settings.BASE_DIR) / 'data/customers/customers.json'
        if not base.exists():
            self.stdout.write('No customers.json found')
            return
        users = json.loads(base.read_text())
        for u in users:
            User.objects.update_or_create(id=u['id'], defaults={
                'username': u['username'],
                'email': u['email'],
                'phone': u.get('phone',''),
                'address': u.get('address',''),
                'role': u.get('role','customer')
            })
        self.stdout.write(self.style.SUCCESS('Restore completed'))
