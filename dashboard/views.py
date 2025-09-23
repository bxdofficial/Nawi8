from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.db.models import Sum, Count
from orders.models import Order
from catalog.models import Product

@staff_member_required
def index(request):
    revenue = Order.objects.filter(status__in=['paid','shipped','delivered']).aggregate(total=Sum('total'))['total'] or 0
    pending = Order.objects.filter(status='pending').count()
    products = Product.objects.count()
    recent_orders = Order.objects.order_by('-created_at')[:10]
    return render(request, 'dashboard/index.html', {
        'revenue': revenue,
        'pending': pending,
        'products': products,
        'recent_orders': recent_orders,
    })
