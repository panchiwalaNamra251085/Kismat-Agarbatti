
from django.db import models


class ProductCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Product(models.Model):

    PRODUCT_TYPES = [
        ('AGARBATTI', 'Agarbatti'),
        ('DHOOP', 'Dhoop'),
        ('CONE', 'Dhoop Cone'),
        ('SAMBRANI', 'Sambrani'),
        ('OTHER', 'Other'),
    ]

    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=50, unique=True)
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.PROTECT,
        related_name='products'
    )

    product_type = models.CharField(
        max_length=20,
        choices=PRODUCT_TYPES
    )

    fragrance = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)

    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)

    weight_grams = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.sku})"
