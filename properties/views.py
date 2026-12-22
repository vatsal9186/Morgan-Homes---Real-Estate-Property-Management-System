from django.shortcuts import render


def property_list(request):
    purpose = request.GET.get('purpose', '').strip().lower()
    query = request.GET.get('q', '').strip()
    extra = None
    if purpose in ('buy', 'rent') or query:
        parts = []
        if purpose in ('buy', 'rent'):
            parts.append(f'Purpose: {purpose.title()}')
        if query:
            parts.append(f'Search: "{query}"')
        extra = 'Active filters — ' + ' | '.join(parts)

    return render(
        request,
        'core/module_placeholder.html',
        {
            'app_label': 'Properties App',
            'page_title': 'Property Listings',
            'icon': 'bi-house-door',
            'description': 'Browse properties available for buying or renting. Full property models, media uploads, and search filters will be added in upcoming weeks.',
            'extra_info': extra,
        },
    )
