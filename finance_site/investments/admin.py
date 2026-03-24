from django.contrib import admin
from .models import Investment


@admin.register(Investment)
class InvestmentAdmin(admin.ModelAdmin):
    list_display  = ('name', 'user', 'investment_type', 'risk_level',
                     'invested_amount', 'current_value', 'purchase_date')
    list_filter   = ('investment_type', 'risk_level')
    search_fields = ('name', 'user__username')
    ordering      = ('-purchase_date',)