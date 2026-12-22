from django.shortcuts import render


def index(request):
    return render(
        request,
        'core/module_placeholder.html',
        {
            'app_label': 'Enquiries App',
            'page_title': 'Property Enquiries',
            'icon': 'bi-envelope-paper',
            'description': 'Submit and manage customer enquiries for properties available for buying or renting.',
        },
    )
