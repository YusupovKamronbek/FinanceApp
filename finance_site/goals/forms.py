from django import forms
from decimal import Decimal
from .models import Goal

ICON_CHOICES = [
    ('🎯', '🎯 Цель'),
    ('🏠', '🏠 Жильё'),
    ('🚗', '🚗 Авто'),
    ('✈️', '✈️ Путешествие'),
    ('📱', '📱 Гаджет'),
    ('🎓', '🎓 Образование'),
    ('💰', '💰 Накопления'),
    ('🏋️', '🏋️ Здоровье'),
    ('💍', '💍 Свадьба'),
    ('🎮', '🎮 Развлечения'),
]


class GoalForm(forms.ModelForm):
    icon = forms.ChoiceField(
        choices=ICON_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Иконка',
    )

    class Meta:
        model  = Goal
        fields = [
            'title', 'description', 'target_amount',
            'current_amount', 'deadline', 'status', 'icon',
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class':       'form-control',
                'placeholder': 'Название цели',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows':  3,
            }),
            'target_amount': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0.01',
            }),
            'current_amount': forms.NumberInput(attrs={
                'class':       'form-control',
                'placeholder': '0.00',
                'step':        '0.01',
                'min':         '0',
            }),
            'deadline': forms.DateInput(attrs={
                'class': 'form-control',
                'type':  'date',
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
            }),
        }
        labels = {
            'title':          'Название',
            'description':    'Описание',
            'target_amount':  'Целевая сумма',
            'current_amount': 'Уже накоплено',
            'deadline':       'Дедлайн',
            'status':         'Статус',
        }


class GoalDepositForm(forms.Form):
    amount = forms.DecimalField(
        max_digits=12,
        decimal_places=2,
        min_value=Decimal('0.01'),
        widget=forms.NumberInput(attrs={
            'class':       'form-control form-control-lg',
            'placeholder': '0.00',
            'step':        '0.01',
        }),
        label='Сумма пополнения',
    )