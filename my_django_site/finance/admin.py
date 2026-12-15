from django.contrib import admin
from .models import (
    ExpenseCategory,
    Expense,
    FinancialTransaction,
)


# Expense Category Admin
@admin.register(ExpenseCategory)
class ExpenseCategoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'description',
    )

    search_fields = ('name',)
    ordering = ('name',)


# Expense Admin
@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = (
        'expense_number',
        'title',
        'category',
        'amount',
        'expense_date',
        'payment_method',
    )

    list_filter = (
        'category',
        'payment_method',
        'expense_date',
    )

    search_fields = (
        'expense_number',
        'title',
        'category__name',
    )

    ordering = ('-expense_date',)
    date_hierarchy = 'expense_date'


# Financial Transaction Admin
@admin.register(FinancialTransaction)
class FinancialTransactionAdmin(admin.ModelAdmin):
    list_display = (
        'transaction_number',
        'transaction_type',
        'amount',
        'transaction_date',
        'reference_number',
    )

    list_filter = (
        'transaction_type',
        'transaction_date',
    )

    search_fields = (
        'transaction_number',
        'reference_number',
        'description',
    )

    ordering = ('-transaction_date',)
    date_hierarchy = 'transaction_date'