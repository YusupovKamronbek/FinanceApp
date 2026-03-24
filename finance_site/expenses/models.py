from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class Category(models.Model):
    CATEGORY_CHOICES = [
        ('food', 'Питание'),
        ('transport', 'Транспорт'),
        ('housing', 'Жильё'),
        ('entertainment', 'Развлечения'),
        ('health', 'Здоровье'),
        ('clothing', 'Одежда'),
        ('education', 'Образование'),
        ('other', 'Другое'),
    ]
    ICON_MAP = {
        'food': '🍔', 'transport': '🚗', 'housing': '🏠',
        'entertainment': '🎬', 'health': '💊', 'clothing': '👕',
        'education': '📚', 'other': '💰',
    }
    COLOR_MAP = {
        'food': '#f59e0b', 'transport': '#3b82f6', 'housing': '#8b5cf6',
        'entertainment': '#ec4899', 'health': '#10b981', 'clothing': '#f97316',
        'education': '06b6d4', 'other': '#6b7280',
    }

    name  = models.CharField(max_length=100, verbose_name='Название')
    slug  = models.CharField(max_length=50, choices=CATEGORY_CHOICES, unique=True)
    icon  = models.CharField(max_length=10, default='💰')
    color = models.CharField(max_length=7, default='#6366f1')

    class Meta:
        verbose_name        = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.icon  = self.ICON_MAP.get(self.slug, '💰')
        self.color = self.COLOR_MAP.get(self.slug, '#6366f1')
        super().save(*args, **kwargs)


class Expense(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='expenses'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='expenses',
    )
    title      = models.CharField(max_length=200, verbose_name='Название')
    amount     = models.DecimalField(
        max_digits=12, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name='Сумма',
    )
    date       = models.DateField(verbose_name='Дата')
    note       = models.TextField(blank=True, verbose_name='Заметка')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering            = ['-date', '-created_at']
        verbose_name        = 'Расход'
        verbose_name_plural = 'Расходы'

    def __str__(self):
        return f'{self.title} — {self.amount}'