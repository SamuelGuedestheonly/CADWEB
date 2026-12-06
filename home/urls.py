from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
uripatterns = [
    path('', views.index, name="index"),
    path('categoria/', views.categoria, name="categoria"),
]
]