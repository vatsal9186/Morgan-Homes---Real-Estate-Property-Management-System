from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render


@login_required
def dashboard(request):
    if not request.user.is_staff:
        raise PermissionDenied('Administrator access is required.')

    return render(
        request,
        'core/module_placeholder.html',
        {
            'app_label': 'Administration App',
            'page_title': 'Administration Dashboard',
            'icon': 'bi-speedometer2',
            'description': 'Manage property listings, categories, enquiries, viewing appointments, seller requests, and agents.',
        },
    )
