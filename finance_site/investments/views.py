from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
import json

from .models import Investment
from .forms import InvestmentForm


@login_required
def investment_list(request):
    investments    = Investment.objects.filter(user=request.user)
    total_invested = investments.aggregate(t=Sum('invested_amount'))['t'] or 0
    total_current  = investments.aggregate(t=Sum('current_value'))['t'] or 0
    total_profit   = total_current - total_invested

    # Chart data: по типу инвестиций
    type_data = {}
    for inv in investments:
        label = inv.get_investment_type_display()
        type_data[label] = float(type_data.get(label, 0)) + float(inv.current_value)

    context = {
        'investments':    investments,
        'total_invested': total_invested,
        'total_current':  total_current,
        'total_profit':   total_profit,
        'chart_labels':   json.dumps(list(type_data.keys())),
        'chart_values':   json.dumps(list(type_data.values())),
    }
    return render(request, 'investments/investment_list.html', context)


@login_required
def investment_create(request):
    if request.method == 'POST':
        form = InvestmentForm(request.POST)
        if form.is_valid():
            inv      = form.save(commit=False)
            inv.user = request.user
            inv.save()
            messages.success(request, '📈 Инвестиция добавлена!')
            return redirect('investments:list')
    else:
        form = InvestmentForm()
    return render(request, 'investments/investment_form.html', {
        'form': form, 'action': 'Добавить инвестицию'
    })


@login_required
def investment_update(request, pk):
    inv = get_object_or_404(Investment, pk=pk, user=request.user)
    if request.method == 'POST':
        form = InvestmentForm(request.POST, instance=inv)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Инвестиция обновлена!')
            return redirect('investments:list')
    else:
        form = InvestmentForm(instance=inv)
    return render(request, 'investments/investment_form.html', {
        'form': form, 'action': 'Редактировать инвестицию', 'investment': inv
    })


@login_required
def investment_delete(request, pk):
    inv = get_object_or_404(Investment, pk=pk, user=request.user)
    if request.method == 'POST':
        inv.delete()
        messages.success(request, '🗑️ Инвестиция удалена.')
        return redirect('investments:list')
    return render(request, 'investments/investment_confirm_delete.html', {'investment': inv})