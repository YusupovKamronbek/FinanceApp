from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from .models import Budget
from .forms import BudgetForm


@login_required
def budget_list(request):
    budgets = Budget.objects.filter(user=request.user).select_related('category')
    now     = timezone.now().date()

    active_budgets = [b for b in budgets if b.start_date <= now <= b.end_date]
    past_budgets   = [b for b in budgets if b.end_date < now]

    context = {
        'active_budgets': active_budgets,
        'past_budgets':   past_budgets,
    }
    return render(request, 'budget/budget_list.html', context)


@login_required
def budget_create(request):
    if request.method == 'POST':
        form = BudgetForm(request.POST)
        if form.is_valid():
            budget      = form.save(commit=False)
            budget.user = request.user
            budget.save()
            messages.success(request, '✅ Бюджет создан!')
            return redirect('budget:list')
    else:
        form = BudgetForm()
    return render(request, 'budget/budget_form.html', {
        'form': form, 'action': 'Создать бюджет'
    })


@login_required
def budget_update(request, pk):
    budget = get_object_or_404(Budget, pk=pk, user=request.user)
    if request.method == 'POST':
        form = BudgetForm(request.POST, instance=budget)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Бюджет обновлён!')
            return redirect('budget:list')
    else:
        form = BudgetForm(instance=budget)
    return render(request, 'budget/budget_form.html', {
        'form': form, 'action': 'Редактировать бюджет', 'budget': budget
    })


@login_required
def budget_delete(request, pk):
    budget = get_object_or_404(Budget, pk=pk, user=request.user)
    if request.method == 'POST':
        budget.delete()
        messages.success(request, '🗑️ Бюджет удалён.')
        return redirect('budget:list')
    return render(request, 'budget/budget_confirm_delete.html', {'budget': budget})