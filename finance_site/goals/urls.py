from django.urls import path
from . import views

app_name = 'goals'

urlpatterns = [
    path('',                     views.goal_list,    name='list'),
    path('add/',                 views.goal_create,  name='create'),
    path('<int:pk>/edit/',       views.goal_update,  name='update'),
    path('<int:pk>/deposit/',    views.goal_deposit, name='deposit'),
    path('<int:pk>/delete/',     views.goal_delete,  name='delete'),
]