
from django.db import models


class RawMaterial(models.Model):

    UNIT_CHOICES = [
        ('KG', 'Kilogram'),
        ('GRAM', 'Gram'),
        ('LITRE', 'Litre'),
        ('ML', 'Millilitre'),
        ('PACKET', 'Packet'),
        ('PCS', 'Pieces'),
    ]

    name = models.CharField(max_length=150, unique=True)
    material_code = models.CharField(max_length=50, unique=True)
    unit = models.CharField(max_length=20, choices=UNIT_CHOICES)

    current_stock = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        default=0
    )

    minimum_stock = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        default=0
    )

    purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.material_code})"

    @property
    def is_low_stock(self):
        return self.current_stock <= self.minimum_stock


class StockMovement(models.Model):

    MOVEMENT_TYPES = [
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
        ('ADJUSTMENT', 'Stock Adjustment'),
    ]

    material = models.ForeignKey(
        RawMaterial,
        on_delete=models.PROTECT,
        related_name='stock_movements'
    )

    movement_type = models.CharField(
        max_length=20,
        choices=MOVEMENT_TYPES
    )

    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=3
    )

    reference = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.material.name} - {self.movement_type}"
