from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class Investment(models.Model):
    TYPE_CHOICES = [
        ('stocks',      'Акции'),
        ('bonds',       'Облигации'),
        ('crypto',      'Криптовалюта'),
        ('real_estate', 'Недвижимость'),
        ('fund',        'Фонд (ETF/ПИФ)'),
        ('deposit',     'Банковский депозит'),
        ('other',       'Другое'),
    ]

    RISK_CHOICES = [
        ('low',    'Низкий'),
        ('medium', 'Средний'),
        ('high',   'Высокий'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='investments'
    )
    name = models.CharField(max_length=200, verbose_name='Название')
    investment_type = models.CharField(
        max_length=20, choices=TYPE_CHOICES, verbose_name='Тип'
    )
    risk_level = models.CharField(
        max_length=10, choices=RISK_CHOICES, default='medium', verbose_name='Риск'
    )
    invested_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name='Вложено',
    )
    current_value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0'))],
        verbose_name='Текущая стоимость',
    )
    purchase_date = models.DateField(verbose_name='Дата покупки')
    note          = models.TextField(blank=True, verbose_name='Заметка')
    created_at    = models.DateTimeField(auto_now_add=True)
    updated_at    = models.DateTimeField(auto_now=True)

    class Meta:
        ordering            = ['-purchase_date']
        verbose_name        = 'Инвестиция'
        verbose_name_plural = 'Инвестиции'

    def __str__(self):
        return f'{self.name} — {self.current_value}'

    @property
    def profit_loss(self):
        return self.current_value - self.invested_amount

    @property
    def profit_loss_percent(self):
        if self.invested_amount == 0:
            return Decimal('0')
        return (
            (self.current_value - self.invested_amount)
            / self.invested_amount * 100
        ).quantize(Decimal('0.01'))

    @property
    def is_profitable(self):
        return self.current_value >= self.invested_amount