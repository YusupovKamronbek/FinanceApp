from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class SavingAccount(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='saving_accounts'
    )
    name = models.CharField(max_length=200, verbose_name='Название счёта')
    balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0'),
        verbose_name='Баланс',
    )
    target = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True, blank=True,
        verbose_name='Цель накопления',
    )
    interest_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal('0'),
        verbose_name='Процентная ставка (%)',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Счёт накоплений'
        verbose_name_plural = 'Счета накоплений'

    def __str__(self):
        return f'{self.name} — {self.balance}'

    @property
    def progress_percent(self):
        if not self.target or self.target == 0:
            return 0
        return min(int((self.balance / self.target) * 100), 100)


class SavingTransaction(models.Model):
    TYPE_CHOICES = [
        ('deposit',    'Пополнение'),
        ('withdrawal', 'Снятие'),
    ]

    account = models.ForeignKey(
        SavingAccount, on_delete=models.CASCADE, related_name='transactions'
    )
    transaction_type = models.CharField(max_length=15, choices=TYPE_CHOICES)
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
    )
    note       = models.TextField(blank=True)
    date       = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering            = ['-date', '-created_at']
        verbose_name        = 'Транзакция'
        verbose_name_plural = 'Транзакции'

    def __str__(self):
        return f'{self.get_transaction_type_display()} — {self.amount}'