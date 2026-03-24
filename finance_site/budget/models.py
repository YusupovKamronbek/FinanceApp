from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class Budget(models.Model):
    PERIOD_CHOICES = [
        ('monthly', 'Ежемесячный'),
        ('weekly',  'Еженедельный'),
        ('yearly',  'Ежегодный'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='budgets'
    )
    category = models.ForeignKey(
        'expenses.Category', on_delete=models.CASCADE, related_name='budgets'
    )
    period = models.CharField(
        max_length=10, choices=PERIOD_CHOICES, default='monthly'
    )
    limit_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name='Лимит',
    )
    start_date = models.DateField(verbose_name='Начало периода')
    end_date   = models.DateField(verbose_name='Конец периода')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering            = ['-start_date']
        verbose_name        = 'Бюджет'
        verbose_name_plural = 'Бюджеты'

    def __str__(self):
        return f'{self.category.name} — {self.limit_amount}'

    @property
    def spent_amount(self):
        from expenses.models import Expense
        result = (
            Expense.objects.filter(
                user=self.user,
                category=self.category,
                date__range=[self.start_date, self.end_date],
            ).aggregate(total=models.Sum('amount'))['total']
        )
        return result or Decimal('0')

    @property
    def remaining_amount(self):
        return self.limit_amount - self.spent_amount

    @property
    def usage_percent(self):
        if self.limit_amount == 0:
            return 0
        return min(int((self.spent_amount / self.limit_amount) * 100), 100)

    @property
    def is_exceeded(self):
        return self.spent_amount > self.limit_amount

    @property
    def status_color(self):
        pct = self.usage_percent
        if pct >= 100:
            return 'danger'
        if pct >= 80:
            return 'warning'
        return 'success'