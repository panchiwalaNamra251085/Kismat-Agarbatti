from django.contrib import admin
from .models import ProductionBatch, MaterialConsumption


class MaterialConsumptionInline(admin.TabularInline):
    model = MaterialConsumption
    extra = 1


@admin.register(ProductionBatch)
class ProductionBatchAdmin(admin.ModelAdmin):
    list_display = (
        'batch_number',
        'product',
        'planned_quantity',
        'produced_quantity',
        'production_date',
        'status',
    )
    list_filter = ('status', 'production_date')
    search_fields = ('batch_number', 'product__name')
    inlines = [MaterialConsumptionInline]


@admin.register(MaterialConsumption)
class MaterialConsumptionAdmin(admin.ModelAdmin):
    list_display = ('batch', 'raw_material', 'quantity_used')
    search_fields = ('batch__batch_number', 'raw_material__name')