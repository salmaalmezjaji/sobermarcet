from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='products'),
    path('offers/', views.offer_list, name='offers'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
]
