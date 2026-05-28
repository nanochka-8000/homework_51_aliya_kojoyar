from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cat_stats/', views.cat_stats, name='cat_stats'),
]
