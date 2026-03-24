from django import forms
from decimal import Decimal
from .models import SavingAccount, SavingTransaction


class SavingAccountForm(forms.ModelForm):
    class Meta:
        model  = SavingAccount
        fields = ['name', 'balance', 'target', 'interest_rate']
        widgets = {
            'name': forms.TextInput(attrs={
                'class':       'form-control',
                'placeholder': 'Например: Подушка безопасности',
            }),
            'balance': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0',
            }),
            'target': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0',
            }),
            'interest_rate': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0',
            }),
        }
        labels = {
            'name':          'Название счёта',
            'balance':       'Текущий баланс',
            'target':        'Целевая сумма',
            'interest_rate': 'Ставка (%)',
        }


class SavingTransactionForm(forms.ModelForm):
    class Meta:
        model  = SavingTransaction
        fields = ['transaction_type', 'amount', 'date', 'note']
        widgets = {
            'transaction_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'amount': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0.01',
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type':  'date',
            }),
            'note': forms.Textarea(attrs={
                'class':       'form-control',
                'rows':        2,
                'placeholder': 'Заметка...',
            }),
        }
        labels = {
            'transaction_type': 'Тип',
            'amount':           'Сумма',
            'date':             'Дата',
            'note':             'Заметка',
        }