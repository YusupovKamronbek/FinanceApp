from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from datetime import date

from .models import SavingAccount, SavingTransaction
from .forms import SavingAccountForm, SavingTransactionForm


@login_required
def saving_list(request):
    accounts     = SavingAccount.objects.filter(user=request.user)
    total_saved  = accounts.aggregate(t=Sum('balance'))['t'] or 0
    total_target = accounts.aggregate(t=Sum('target'))['t'] or 0

    context = {
        'accounts':     accounts,
        'total_saved':  total_saved,
        'total_target': total_target,
    }
    return render(request, 'savings/saving_list.html', context)


@login_required
def saving_create(request):
    if request.method == 'POST':
        form = SavingAccountForm(request.POST)
        if form.is_valid():
            account      = form.save(commit=False)
            account.user = request.user
            account.save()
            messages.success(request, '✅ Счёт накоплений создан!')
            return redirect('savings:list')
    else:
        form = SavingAccountForm()
    return render(request, 'savings/saving_form.html', {
        'form': form, 'action': 'Создать счёт'
    })


@login_required
def saving_update(request, pk):
    account = get_object_or_404(SavingAccount, pk=pk, user=request.user)
    if request.method == 'POST':
        form = SavingAccountForm(request.POST, instance=account)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Счёт обновлён!')
            return redirect('savings:list')
    else:
        form = SavingAccountForm(instance=account)
    return render(request, 'savings/saving_form.html', {
        'form': form, 'action': 'Редактировать счёт', 'account': account
    })


@login_required
def saving_delete(request, pk):
    account = get_object_or_404(SavingAccount, pk=pk, user=request.user)
    if request.method == 'POST':
        account.delete()
        messages.success(request, '🗑️ Счёт удалён.')
        return redirect('savings:list')
    return render(request, 'savings/saving_confirm_delete.html', {'account': account})


@login_required
def saving_transaction_add(request, pk):
    account = get_object_or_404(SavingAccount, pk=pk, user=request.user)
    if request.method == 'POST':
        form = SavingTransactionForm(request.POST)
        if form.is_valid():
            txn         = form.save(commit=False)
            txn.account = account
            txn.save()
            if txn.transaction_type == 'deposit':
                account.balance += txn.amount
            else:
                account.balance = max(account.balance - txn.amount, 0)
            account.save()
            messages.success(request, '✅ Транзакция добавлена!')
            return redirect('savings:list')
    else:
        form = SavingTransactionForm(initial={'date': date.today()})
    return render(request, 'savings/saving_transaction_form.html', {
        'form': form, 'account': account
    })