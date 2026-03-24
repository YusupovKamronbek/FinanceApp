from django.contrib import admin
from .models import Budget


@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display  = ('category', 'user', 'period', 'limit_amount', 'start_date', 'end_date')
    list_filter   = ('period', 'category')
    search_fields = ('category__name', 'user__username')
    ordering      = ('-start_date',)