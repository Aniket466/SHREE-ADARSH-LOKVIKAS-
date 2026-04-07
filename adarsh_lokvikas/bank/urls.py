from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('schemes/', views.schemes, name='schemes'),
    path('branches/', views.branches, name='branches'),
    path('contact/', views.contact, name='contact'),
]
