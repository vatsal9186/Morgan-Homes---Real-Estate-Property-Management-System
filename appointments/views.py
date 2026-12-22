from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def index(request):
    return render(
        request,
        'core/module_placeholder.html',
        {
            'app_label': 'Appointments App',
            'page_title': 'Viewing Appointments',
            'icon': 'bi-calendar-event',
            'description': 'Request and track property viewing appointments with Morgan Homes agents.',
        },
    )
