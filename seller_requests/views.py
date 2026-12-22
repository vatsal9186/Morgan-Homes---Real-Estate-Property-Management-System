from django.shortcuts import render


def index(request):
    return render(
        request,
        'core/module_placeholder.html',
        {
            'app_label': 'Seller / Landlord Requests App',
            'page_title': 'Sell or Let Your Property',
            'icon': 'bi-key',
            'description': 'Sellers and landlords can submit property listing and valuation requests here.',
        },
    )
