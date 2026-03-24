from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views as core_views

urlpatterns = [
    path('admin/',       admin.site.urls),
    path('',             include('core.urls')),
    path('login/',       core_views.login_view,    name='login'),
    path('register/',    core_views.register_view, name='register'),
    path('logout/',      core_views.logout_view,   name='logout'),
    path('expenses/',    include('expenses.urls')),
    path('budget/',      include('budget.urls')),
    path('goals/',       include('goals.urls')),
    path('savings/',     include('savings.urls')),
    path('investments/', include('investments.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)