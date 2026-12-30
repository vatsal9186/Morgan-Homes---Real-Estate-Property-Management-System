from django.contrib import admin

from .models import Agent


@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'role', 'email', 'phone', 'is_active')
    list_filter = ('is_active', 'role')
    search_fields = ('full_name', 'email', 'specialties')
    prepopulated_fields = {'slug': ('full_name',)}
