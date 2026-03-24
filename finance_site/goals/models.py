from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class Goal(models.Model):
    STATUS_CHOICES = [
        ('active',    'Активна'),
        ('achieved',  'Достигнута'),
        ('paused',    'На паузе'),
        ('cancelled', 'Отменена'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='goals'
    )
    title = models.CharField(max_length=200, verbose_name='Название')
    description = models.TextField(blank=True, verbose_name='Описание')
    target_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name='Целевая сумма',
    )
    current_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0'),
        validators=[MinValueValidator(Decimal('0'))],
        verbose_name='Накоплено',
    )
    deadline   = models.DateField(null=True, blank=True, verbose_name='Дедлайн')
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    icon       = models.CharField(max_length=10, default='🎯')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering            = ['-created_at']
        verbose_name        = 'Цель'
        verbose_name_plural = 'Цели'

    def __str__(self):
        return self.title

    @property
    def progress_percent(self):
        if self.target_amount == 0:
            return 0
        return min(int((self.current_amount / self.target_amount) * 100), 100)

    @property
    def remaining_amount(self):
        return max(self.target_amount - self.current_amount, Decimal('0'))

    @property
    def is_achieved(self):
        return self.current_amount >= self.target_amount