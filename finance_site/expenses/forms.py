from django import forms
from .models import Expense, Category


class ExpenseForm(forms.ModelForm):
    class Meta:
        model  = Expense
        fields = ['title', 'amount', 'category', 'date', 'note']
        widgets = {
            'title': forms.TextInput(attrs={
                'class':       'form-control',
                'placeholder': 'Например: Обед в кафе',
            }),
            'amount': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0.01',
            }),
            'category': forms.Select(attrs={
                'class': 'form-select',
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type':  'date',
            }),
            'note': forms.Textarea(attrs={
                'class':       'form-control',
                'rows':        3,
                'placeholder': 'Дополнительные заметки...',
            }),
        }
        labels = {
            'title':    'Название',
            'amount':   'Сумма',
            'category': 'Категория',
            'date':     'Дата',
            'note':     'Заметка',
        }