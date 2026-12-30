from decimal import Decimal, InvalidOperation

from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from categories.models import Category

from .models import Property


def _filter_properties(request, forced_purpose=None):
    """Apply safe search and filter parameters to active Property listings."""
    queryset = Property.objects.filter(is_active=True).select_related('category', 'agent')
    warnings = []

    purpose = forced_purpose or request.GET.get('purpose', '').strip().lower()
    if purpose in ('buy', 'rent'):
        queryset = queryset.filter(listing_type=purpose)
    elif purpose:
        warnings.append('Invalid listing purpose ignored. Showing all active properties.')
        purpose = ''

    query = request.GET.get('q', '').strip()
    if query:
        queryset = queryset.filter(
            Q(title__icontains=query)
            | Q(city__icontains=query)
            | Q(neighborhood__icontains=query)
            | Q(description__icontains=query)
            | Q(category__name__icontains=query)
        )

    category_slug = request.GET.get('category', '').strip()
    if category_slug:
        queryset = queryset.filter(category__slug=category_slug)

    min_price_raw = request.GET.get('min_price', '').strip()
    min_price = None
    if min_price_raw:
        try:
            min_price = Decimal(min_price_raw)
            if min_price < 0:
                warnings.append('Minimum price cannot be negative and was ignored.')
                min_price = None
            else:
                queryset = queryset.filter(price__gte=min_price)
        except InvalidOperation:
            warnings.append('Minimum price must be a valid number and was ignored.')

    max_price_raw = request.GET.get('max_price', '').strip()
    max_price = None
    if max_price_raw:
        try:
            max_price = Decimal(max_price_raw)
            if max_price < 0:
                warnings.append('Maximum price cannot be negative and was ignored.')
                max_price = None
            else:
                queryset = queryset.filter(price__lte=max_price)
        except InvalidOperation:
            warnings.append('Maximum price must be a valid number and was ignored.')

    if min_price is not None and max_price is not None and min_price > max_price:
        warnings.append('Minimum price is greater than maximum price; please adjust your range.')

    bedrooms_raw = request.GET.get('bedrooms', '').strip()
    if bedrooms_raw:
        try:
            bedrooms = int(bedrooms_raw)
            if bedrooms < 0:
                warnings.append('Bedrooms filter cannot be negative and was ignored.')
            else:
                queryset = queryset.filter(bedrooms__gte=bedrooms)
        except ValueError:
            warnings.append('Bedrooms filter must be a whole number and was ignored.')
            bedrooms_raw = ''

    categories = Category.objects.filter(is_active=True).order_by('name')

    return {
        'properties': queryset,
        'categories': categories,
        'filter_warnings': warnings,
        'selected_purpose': purpose,
        'search_query': query,
        'selected_category': category_slug,
        'min_price': min_price_raw if min_price is not None else '',
        'max_price': max_price_raw if max_price is not None else '',
        'selected_bedrooms': bedrooms_raw,
    }


def property_list(request):
    """All active properties with combined Buy/Rent search and filters."""
    context = _filter_properties(request)
    context.update(
        {
            'page_heading': 'Explore Properties',
            'page_subheading': 'Search all active properties available for buying or renting.',
            'show_purpose_filter': True,
        }
    )
    return render(request, 'properties/property_list.html', context)


def buy_properties(request):
    """Dedicated public page for properties available to buy."""
    context = _filter_properties(request, forced_purpose='buy')
    context.update(
        {
            'page_heading': 'Properties for Sale',
            'page_subheading': 'Browse active homes, apartments, villas, and commercial spaces to buy.',
            'show_purpose_filter': False,
        }
    )
    return render(request, 'properties/property_list.html', context)


def rent_properties(request):
    """Dedicated public page for properties available to rent."""
    context = _filter_properties(request, forced_purpose='rent')
    context.update(
        {
            'page_heading': 'Properties for Rent',
            'page_subheading': 'Discover comfortable residential and commercial properties available to let.',
            'show_purpose_filter': False,
        }
    )
    return render(request, 'properties/property_list.html', context)


def property_detail(request, slug):
    """Detailed view for an active property with enquiry and viewing CTAs."""
    property_obj = get_object_or_404(
        Property.objects.select_related('category', 'agent'),
        slug=slug,
        is_active=True,
    )
    related_properties = (
        Property.objects.filter(
            is_active=True,
            listing_type=property_obj.listing_type,
        )
        .exclude(pk=property_obj.pk)
        .select_related('category', 'agent')[:3]
    )
    return render(
        request,
        'properties/property_detail.html',
        {
            'property': property_obj,
            'related_properties': related_properties,
        },
    )
