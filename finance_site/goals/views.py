from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Goal
from .forms import GoalForm, GoalDepositForm


@login_required
def goal_list(request):
    goals    = Goal.objects.filter(user=request.user)
    active   = goals.filter(status='active')
    achieved = goals.filter(status='achieved')
    paused   = goals.filter(status='paused')

    context = {
        'active_goals':   active,
        'achieved_goals': achieved,
        'paused_goals':   paused,
        'total_saved':    sum(g.current_amount for g in goals),
        'total_target':   sum(g.target_amount  for g in goals),
    }
    return render(request, 'goals/goal_list.html', context)


@login_required
def goal_create(request):
    if request.method == 'POST':
        form = GoalForm(request.POST)
        if form.is_valid():
            goal      = form.save(commit=False)
            goal.user = request.user
            goal.save()
            messages.success(request, '🎯 Цель создана!')
            return redirect('goals:list')
    else:
        form = GoalForm()
    return render(request, 'goals/goal_form.html', {
        'form': form, 'action': 'Создать цель'
    })


@login_required
def goal_update(request, pk):
    goal = get_object_or_404(Goal, pk=pk, user=request.user)
    if request.method == 'POST':
        form = GoalForm(request.POST, instance=goal)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Цель обновлена!')
            return redirect('goals:list')
    else:
        form = GoalForm(instance=goal)
    return render(request, 'goals/goal_form.html', {
        'form': form, 'action': 'Редактировать цель', 'goal': goal
    })


@login_required
def goal_deposit(request, pk):
    goal = get_object_or_404(Goal, pk=pk, user=request.user)
    if request.method == 'POST':
        form = GoalDepositForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data['amount']
            goal.current_amount += amount
            if goal.is_achieved:
                goal.status = 'achieved'
                messages.success(request, '🏆 Поздравляем! Цель достигнута!')
            else:
                messages.success(request, f'💰 Добавлено {amount} к цели!')
            goal.save()
            return redirect('goals:list')
    else:
        form = GoalDepositForm()
    return render(request, 'goals/goal_deposit.html', {
        'form': form, 'goal': goal
    })


@login_required
def goal_delete(request, pk):
    goal = get_object_or_404(Goal, pk=pk, user=request.user)
    if request.method == 'POST':
        goal.delete()
        messages.success(request, '🗑️ Цель удалена.')
        return redirect('goals:list')
    return render(request, 'goals/goal_confirm_delete.html', {'goal': goal})