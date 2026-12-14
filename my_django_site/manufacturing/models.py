from django.db import models
from products.models import Product
from inventory.models import RawMaterial


class ProductionBatch(models.Model):
    STATUS_CHOICES = [
        ('PLANNED', 'Planned'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    batch_number = models.CharField(max_length=50, unique=True)
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT
    )
    planned_quantity = models.PositiveIntegerField()
    produced_quantity = models.PositiveIntegerField(default=0)
    production_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PLANNED'
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.batch_number


class MaterialConsumption(models.Model):
    batch = models.ForeignKey(
        ProductionBatch,
        on_delete=models.CASCADE,
        related_name='materials'
    )
    raw_material = models.ForeignKey(
        RawMaterial,
        on_delete=models.PROTECT
    )
    quantity_used = models.DecimalField(
        max_digits=12,
        decimal_places=3
    )

    def __str__(self):
        return f"{self.raw_material.name} - {self.quantity_used}"