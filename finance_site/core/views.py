from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.db.models import Sum
from datetime import date
import json

from expenses.models import Expense
from budget.models import Budget
from goals.models import Goal
from investments.models import Investment
from savings.models import SavingAccount
from .forms import RegisterForm


def home(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    return redirect('login')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'👋 С возвращением, {user.username}!')
            return redirect('core:dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'🎉 Добро пожаловать, {user.username}!')
            return redirect('core:dashboard')
    else:
        form = RegisterForm()
    return render(request, 'core/register.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, 'Вы вышли из системы.')
    return redirect('login')


@login_required
def dashboard(request):
    user        = request.user
    now         = date.today()
    month_start = now.replace(day=1)

    monthly_expenses = (
        Expense.objects.filter(user=user, date__gte=month_start)
        .aggregate(total=Sum('amount'))['total'] or 0
    )
    category_expenses = (
        Expense.objects.filter(user=user, date__gte=month_start)
        .values('category__name', 'category__color')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )

    months_labels, months_values = [], []
    for i in range(5, -1, -1):
        month_num  = (now.month - 1 - i) % 12 + 1
        year_num   = now.year if now.month - i > 0 else now.year - 1
        ms         = date(year_num, month_num, 1)
        next_month = month_num % 12 + 1
        next_year  = year_num + (1 if month_num == 12 else 0)
        me         = date(next_year, next_month, 1)
        total = (
            Expense.objects.filter(user=user, date__gte=ms, date__lt=me)
            .aggregate(t=Sum('amount'))['t'] or 0
        )
        months_labels.append(ms.strftime('%b'))
        months_values.append(float(total))

    active_budgets  = [
        b for b in Budget.objects.filter(user=user).select_related('category')
        if b.start_date <= now <= b.end_date
    ]
    goals           = Goal.objects.filter(user=user, status='active')[:4]
    investments     = Investment.objects.filter(user=user)
    total_invested  = investments.aggregate(t=Sum('invested_amount'))['t'] or 0
    total_current   = investments.aggregate(t=Sum('current_value'))['t'] or 0
    total_savings   = SavingAccount.objects.filter(user=user).aggregate(t=Sum('balance'))['t'] or 0
    recent_expenses = Expense.objects.filter(user=user).select_related('category')[:5]
    tips            = generate_tips(active_budgets, goals)

    context = {
        'monthly_expenses':  monthly_expenses,
        'total_savings':     total_savings,
        'total_invested':    total_invested,
        'investment_profit': total_current - total_invested,
        'active_budgets':    active_budgets,
        'goals':             goals,
        'recent_expenses':   recent_expenses,
        'tips':              tips,
        'cat_labels':    json.dumps([d['category__name'] or 'Другое' for d in category_expenses]),
        'cat_values':    json.dumps([float(d['total']) for d in category_expenses]),
        'cat_colors':    json.dumps([d['category__color'] or '#6b7280' for d in category_expenses]),
        'months_labels': json.dumps(months_labels),
        'months_values': json.dumps(months_values),
    }
    return render(request, 'core/dashboard.html', context)


def generate_tips(active_budgets, goals):
    tips = []
    for budget in active_budgets:
        if budget.is_exceeded:
            tips.append({
                'icon': '🚨', 'type': 'danger',
                'title': f'Превышен бюджет: {budget.category.name}',
                'text': f'Потрачено {budget.spent_amount} из {budget.limit_amount} сум.',
            })
        elif budget.usage_percent >= 80:
            tips.append({
                'icon': '⚠️', 'type': 'warning',
                'title': f'Почти лимит: {budget.category.name}',
                'text': f'Использовано {budget.usage_percent}%. Осталось {budget.remaining_amount} сум.',
            })
    for goal in goals:
        if goal.deadline:
            days_left = (goal.deadline - date.today()).days
            if days_left <= 30 and not goal.is_achieved:
                tips.append({
                    'icon': '⏰', 'type': 'warning',
                    'title': f'Цель скоро истекает: {goal.title}',
                    'text': f'До дедлайна {days_left} дней. Нужно ещё {goal.remaining_amount} сум.',
                })
    if not tips:
        tips.append({
            'icon': '✅', 'type': 'success',
            'title': 'Всё под контролем!',
            'text': 'Ваши финансы в порядке. Продолжайте следить за бюджетом!',
        })
    tips.append({
        'icon': '💡', 'type': 'info',
        'title': 'Совет: правило 50/30/20',
        'text': '50% — нужды, 30% — желания, 20% — накопления.',
    })
    return tips[:4]