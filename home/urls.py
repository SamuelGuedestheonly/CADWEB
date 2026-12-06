from django.urls import path
from . import views


uripatterns = [
    path('', views.index, name="index"),
    path('categoria/', views.categoria, name="categoria"),
]
