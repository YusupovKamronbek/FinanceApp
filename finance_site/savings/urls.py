from django.urls import path
from . import views

app_name = 'savings'

urlpatterns = [
    path('',                          views.saving_list,            name='list'),
    path('add/',                      views.saving_create,          name='create'),
    path('<int:pk>/edit/',            views.saving_update,          name='update'),
    path('<int:pk>/delete/',          views.saving_delete,          name='delete'),
    path('<int:pk>/transaction/add/', views.saving_transaction_add, name='transaction_add'),
]