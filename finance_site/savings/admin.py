from django.contrib import admin
from .models import SavingAccount, SavingTransaction


@admin.register(SavingAccount)
class SavingAccountAdmin(admin.ModelAdmin):
    list_display  = ('name', 'user', 'balance', 'target', 'interest_rate', 'created_at')
    list_filter   = ('user',)
    search_fields = ('name', 'user__username')
    ordering      = ('-created_at',)


@admin.register(SavingTransaction)
class SavingTransactionAdmin(admin.ModelAdmin):
    list_display  = ('account', 'transaction_type', 'amount', 'date', 'created_at')
    list_filter   = ('transaction_type', 'date')
    search_fields = ('account__name',)
    ordering      = ('-date',)