from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'discount', 'available', 'quantity', 'created_at')
    search_fields = ('name', 'description')
    list_filter = ('category', 'available', 'featured')
    prepopulated_fields = {'slug': ('name',)}
