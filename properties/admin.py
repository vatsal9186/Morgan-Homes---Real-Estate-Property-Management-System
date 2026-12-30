from django.contrib import admin

from .models import Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'listing_type',
        'status',
        'price',
        'city',
        'agent',
        'is_featured',
        'is_active',
    )
    list_filter = ('listing_type', 'status', 'is_featured', 'is_active', 'category')
    search_fields = ('title', 'city', 'neighborhood', 'address', 'description')
    prepopulated_fields = {'slug': ('title',)}
