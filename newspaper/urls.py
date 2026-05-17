from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('admin-cache/', views.admin_cache_panel, name='admin_cache_panel'),
]