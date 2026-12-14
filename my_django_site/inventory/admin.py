
from django.contrib import admin
from .models import RawMaterial, StockMovement


@admin.register(RawMaterial)
class RawMaterialAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'material_code',
        'unit',
        'current_stock',
        'minimum_stock',
        'is_low_stock',
        'is_active',
    )

    search_fields = ('name', 'material_code')
    list_filter = ('unit', 'is_active')


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = (
        'material',
        'movement_type',
        'quantity',
        'created_at',
    )

    list_filter = ('movement_type', 'created_at')
    search_fields = ('material__name', 'reference')
