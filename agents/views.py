from django.shortcuts import render


def agent_list(request):
    return render(
        request,
        'core/module_placeholder.html',
        {
            'app_label': 'Agents App',
            'page_title': 'Our Real Estate Agents',
            'icon': 'bi-people',
            'description': 'Meet the Morgan Homes agent team who assist buyers, tenants, sellers, and landlords.',
        },
    )
