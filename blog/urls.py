from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('register/', views.register, name='register'),
    path('news/', views.news, name='news'),
    path('Franchising/', views.Franchising, name='Franchising'),
    path('store/', views.store, name='store'),
    path('about/', views.about, name='about'),
]
