from django.urls import path
from . import views

app_name = 'expenses'

urlpatterns = [
    path('',                 views.expense_list,      name='list'),
    path('add/',             views.expense_create,    name='create'),
    path('<int:pk>/edit/',   views.expense_update,    name='update'),
    path('<int:pk>/delete/', views.expense_delete,    name='delete'),
    path('analytics/',       views.expense_analytics, name='analytics'),
]