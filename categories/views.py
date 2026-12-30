from django.db.models import Count, Q
from django.shortcuts import render

from .models import Category


def category_list(request):
    """Display active property categories with active listing counts."""
    categories = (
        Category.objects.filter(is_active=True)
        .annotate(active_count=Count('properties', filter=Q(properties__is_active=True)))
        .order_by('name')
    )
    return render(request, 'categories/category_list.html', {'categories': categories})
