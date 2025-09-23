from django.core.management.base import BaseCommand
from django.conf import settings
from accounts.models import User
from orders.models import Order, OrderItem
import json, csv
from pathlib import Path

class Command(BaseCommand):
    help = 'Backup customers and orders to data/ as JSON and CSV'

    def handle(self, *args, **options):
        base = Path(settings.BASE_DIR) / 'data'
        base.mkdir(exist_ok=True)
        cust_dir = base / 'customers'
        ord_dir = base / 'orders'
        cust_dir.mkdir(parents=True, exist_ok=True)
        ord_dir.mkdir(parents=True, exist_ok=True)

        # Customers JSON
        users = list(User.objects.all().values('id','username','email','phone','address','role'))
        (cust_dir / 'customers.json').write_text(json.dumps(users, indent=2))

        # Orders JSON
        orders = []
        for o in Order.objects.all():
            orders.append({
                'id': o.id, 'customer_id': o.customer_id, 'total': float(o.total), 'status': o.status,
                'created_at': o.created_at.isoformat(),
                'items': [
                    {'product_id': i.product_id, 'qty': i.qty, 'unit_price': float(i.unit_price)} for i in o.items.all()
                ]
            })
        (ord_dir / 'orders.json').write_text(json.dumps(orders, indent=2))

        # Orders CSV
        with open(ord_dir / 'orders.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['id','customer_id','total','status','created_at'])
            for o in Order.objects.all():
                writer.writerow([o.id, o.customer_id, o.total, o.status, o.created_at])

        self.stdout.write(self.style.SUCCESS('Backup completed'))
