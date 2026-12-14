
from django.contrib import admin
from .models import Product, ProductCategory


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'sku',
        'category',
        'product_type',
        'selling_price',
        'is_active',
    )

    list_filter = ('product_type', 'category', 'is_active')
    search_fields = ('name', 'sku', 'fragrance')
