from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Q
from datetime import date
import json

from .models import Expense, Category
from .forms import ExpenseForm


@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user).select_related('category')

    category_id = request.GET.get('category')
    date_from   = request.GET.get('date_from')
    date_to     = request.GET.get('date_to')
    search      = request.GET.get('q')

    if category_id:
        expenses = expenses.filter(category_id=category_id)
    if date_from:
        expenses = expenses.filter(date__gte=date_from)
    if date_to:
        expenses = expenses.filter(date__lte=date_to)
    if search:
        expenses = expenses.filter(
            Q(title__icontains=search) | Q(note__icontains=search)
        )

    total      = expenses.aggregate(total=Sum('amount'))['total'] or 0
    categories = Category.objects.all()

    category_data = (
        expenses.values('category__name', 'category__color')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )
    chart_labels = [d['category__name'] or 'Без категории' for d in category_data]
    chart_values = [float(d['total']) for d in category_data]
    chart_colors = [d['category__color'] or '#6b7280' for d in category_data]

    context = {
        'expenses':          expenses[:50],
        'total':             total,
        'categories':        categories,
        'chart_labels':      json.dumps(chart_labels),
        'chart_values':      json.dumps(chart_values),
        'chart_colors':      json.dumps(chart_colors),
        'selected_category': category_id,
        'date_from':         date_from,
        'date_to':           date_to,
        'search':            search,
    }
    return render(request, 'expenses/expense_list.html', context)


@login_required
def expense_create(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense      = form.save(commit=False)
            expense.user = request.user
            expense.save()
            messages.success(request, '✅ Расход успешно добавлен!')
            return redirect('expenses:list')
    else:
        form = ExpenseForm(initial={'date': date.today()})
    return render(request, 'expenses/expense_form.html', {
        'form': form, 'action': 'Добавить расход'
    })


@login_required
def expense_update(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Расход обновлён!')
            return redirect('expenses:list')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'expenses/expense_form.html', {
        'form': form, 'action': 'Редактировать расход', 'expense': expense
    })


@login_required
def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        expense.delete()
        messages.success(request, '🗑️ Расход удалён.')
        return redirect('expenses:list')
    return render(request, 'expenses/expense_confirm_delete.html', {'expense': expense})


@login_required
def expense_analytics(request):
    now = date.today()

    months_data = []
    for i in range(5, -1, -1):
        month_num = (now.month - 1 - i) % 12 + 1
        year_num  = now.year if now.month - i > 0 else now.year - 1
        ms        = date(year_num, month_num, 1)
        next_month = month_num % 12 + 1
        next_year  = year_num + (1 if month_num == 12 else 0)
        me = date(next_year, next_month, 1)
        total = (
            Expense.objects.filter(user=request.user, date__gte=ms, date__lt=me)
            .aggregate(total=Sum('amount'))['total'] or 0
        )
        months_data.append({'label': ms.strftime('%b %Y'), 'total': float(total)})

    month_start = now.replace(day=1)
    category_breakdown = (
        Expense.objects.filter(user=request.user, date__gte=month_start)
        .values('category__name', 'category__color', 'category__icon')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )

    context = {
        'months_labels':       json.dumps([d['label'] for d in months_data]),
        'months_values':       json.dumps([d['total'] for d in months_data]),
        'category_breakdown':  category_breakdown,
        'current_month_total': sum(d['total'] for d in months_data[-1:]),
    }
    return render(request, 'expenses/analytics.html', context)