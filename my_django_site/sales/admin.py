from django.contrib import admin
from .models import Customer, SalesOrder, SalesOrderItem


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        'customer_code',
        'full_name',
        'phone',
        'city',
        'is_active',
    )
    search_fields = ('customer_code', 'full_name', 'phone')
    list_filter = ('is_active', 'city', 'state')


class SalesOrderItemInline(admin.TabularInline):
    model = SalesOrderItem
    extra = 1


@admin.register(SalesOrder)
class SalesOrderAdmin(admin.ModelAdmin):
    list_display = (
        'order_number',
        'customer',
        'order_date',
        'status',
    )
    list_filter = ('status', 'order_date')
    search_fields = ('order_number', 'customer__full_name')
    inlines = [SalesOrderItemInline]


@admin.register(SalesOrderItem)
class SalesOrderItemAdmin(admin.ModelAdmin):
    list_display = (
        'sales_order',
        'product',
        'quantity',
        'unit_price',
    )