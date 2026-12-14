
from django.contrib import admin
from .models import PurchaseOrder, PurchaseItem


class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 1


@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):

    list_display = (
        'purchase_number',
        'supplier',
        'order_date',
        'expected_date',
        'status',
    )

    list_filter = ('status', 'order_date')
    search_fields = (
        'purchase_number',
        'supplier__company_name',
    )

    inlines = [PurchaseItemInline]


@admin.register(PurchaseItem)
class PurchaseItemAdmin(admin.ModelAdmin):
    list_display = (
        'purchase_order',
        'raw_material',
        'quantity',
        'unit_price',
    )
