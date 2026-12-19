
from django.contrib import admin
from .models import Product, Order, OrderItem, NewsletterSubscriber


# Product Admin
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = ('name', 'price', 'category', 'featured', 'available')

    list_filter = ('category', 'featured', 'available')

    search_fields = ('name', 'description')


# Order Admin
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = ('id', 'full_name', 'phone', 'total_amount', 'status', 'created_at')

    list_filter = ('status', 'payment_method', 'created_at')

    search_fields = ('full_name', 'email', 'phone')


# Order Item Admin
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = ('order', 'product', 'quantity', 'price')


# Newsletter Admin
@admin.register(NewsletterSubscriber)
class NewsletterAdmin(admin.ModelAdmin):

    list_display = ('email', 'subscribed_at')

    search_fields = ('email',)
