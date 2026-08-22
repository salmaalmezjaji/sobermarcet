from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='products'),
    path('offers/', views.offer_list, name='offers'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('query-demo/', views.query_demo, name='query_demo'),
    path('create/', views.product_create, name='product_create'),
    path('bulk-edit/', views.product_bulk_edit, name='product_bulk_edit'),
]
