from django.shortcuts import render


def category_list(request):
    return render(
        request,
        'core/module_placeholder.html',
        {
            'app_label': 'Categories App',
            'page_title': 'Property Categories',
            'icon': 'bi-grid',
            'description': 'Explore planned property categories such as Apartments, Houses, Villas, Commercial Spaces, and Land Plots.',
        },
    )
