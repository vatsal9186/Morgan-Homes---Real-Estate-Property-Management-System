from django.db.models import Count, Q
from django.shortcuts import render

from .models import Agent


def agent_list(request):
    """Display active Morgan Homes agents and their contact information."""
    agents = (
        Agent.objects.filter(is_active=True)
        .annotate(active_count=Count('properties', filter=Q(properties__is_active=True)))
        .order_by('full_name')
    )
    return render(request, 'agents/agent_list.html', {'agents': agents})
