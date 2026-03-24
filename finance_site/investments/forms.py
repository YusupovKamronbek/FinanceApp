from django import forms
from .models import Investment


class InvestmentForm(forms.ModelForm):
    class Meta:
        model  = Investment
        fields = [
            'name', 'investment_type', 'risk_level',
            'invested_amount', 'current_value', 'purchase_date', 'note',
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class':       'form-control',
                'placeholder': 'Например: Apple акции',
            }),
            'investment_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'risk_level': forms.Select(attrs={
                'class': 'form-select',
            }),
            'invested_amount': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0.01',
            }),
            'current_value': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0',
            }),
            'purchase_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type':  'date',
            }),
            'note': forms.Textarea(attrs={
                'class':       'form-control',
                'rows':        3,
                'placeholder': 'Заметки...',
            }),
        }
        labels = {
            'name':             'Название',
            'investment_type':  'Тип',
            'risk_level':       'Уровень риска',
            'invested_amount':  'Вложено',
            'current_value':    'Текущая стоимость',
            'purchase_date':    'Дата покупки',
            'note':             'Заметка',
        }