
from django.shortcuts import render
from django.db.models import Sum

from products.models import Product
from sales.models import Customer, SalesOrder
from finance.models import Expense
from manufacturing.models import ProductionBatch


def dashboard(request):

    context = {
        'total_products': Product.objects.count(),

        'total_customers': Customer.objects.count(),

        'total_orders': SalesOrder.objects.count(),

        'total_expenses': Expense.objects.aggregate(
            total=Sum('amount')
        )['total'] or 0,

        'total_production_batches': ProductionBatch.objects.count(),
    }

    return render(
        request,
        'reports/dashboard.html',
        context
    )
