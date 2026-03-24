from django.urls import path
from . import views

app_name = 'investments'

urlpatterns = [
    path('',                 views.investment_list,   name='list'),
    path('add/',             views.investment_create, name='create'),
    path('<int:pk>/edit/',   views.investment_update, name='update'),
    path('<int:pk>/delete/', views.investment_delete, name='delete'),
]