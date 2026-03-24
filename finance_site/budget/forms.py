from django import forms
from .models import Budget


class BudgetForm(forms.ModelForm):
    class Meta:
        model  = Budget
        fields = ['category', 'period', 'limit_amount', 'start_date', 'end_date']
        widgets = {
            'category': forms.Select(attrs={
                'class': 'form-select',
            }),
            'period': forms.Select(attrs={
                'class': 'form-select',
            }),
            'limit_amount': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0.01',
            }),
            'start_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type':  'date',
            }),
            'end_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type':  'date',
            }),
        }
        labels = {
            'category':     'Категория',
            'period':       'Период',
            'limit_amount': 'Лимит',
            'start_date':   'Начало',
            'end_date':     'Конец',
        }