
from django.db import models


class Supplier(models.Model):

    supplier_code = models.CharField(
        max_length=30,
        unique=True
    )

    company_name = models.CharField(max_length=200)

    contact_person = models.CharField(max_length=150)

    phone = models.CharField(max_length=15)

    email = models.EmailField(blank=True)

    address = models.TextField()

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100, default="Gujarat")

    pincode = models.CharField(max_length=10, blank=True)

    gst_number = models.CharField(max_length=15, blank=True)

    opening_balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.company_name} ({self.supplier_code})"
