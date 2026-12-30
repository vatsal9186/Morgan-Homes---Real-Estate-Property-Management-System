from django.contrib import messages
from django.db.models import Count, Q
from django.shortcuts import redirect, render

from agents.models import Agent
from categories.models import Category
from properties.models import Property

from .forms import ContactForm


def home(request):
    """Landing page showcasing featured properties, categories, and workflows."""
    featured_properties = (
        Property.objects.filter(is_active=True, status='available')
        .select_related('category', 'agent')
        .order_by('-is_featured', '-created_at')[:6]
    )
    categories = (
        Category.objects.filter(is_active=True)
        .annotate(active_count=Count('properties', filter=Q(properties__is_active=True)))
        .order_by('name')[:6]
    )
    services_overview = [
        {
            'title': 'Buy a Home',
            'description': 'Explore verified houses, apartments, and villas ready for purchase.',
            'icon': 'bi-house-check',
            'url_name': 'properties:buy',
            'cta': 'Browse Buy',
        },
        {
            'title': 'Rent a Property',
            'description': 'Find flexible residential and commercial rentals in prime locations.',
            'icon': 'bi-building-check',
            'url_name': 'properties:rent',
            'cta': 'Browse Rent',
        },
        {
            'title': 'Property Enquiries',
            'description': 'Ask questions directly about pricing, floor plans, or availability.',
            'icon': 'bi-envelope-paper',
            'url_name': 'enquiries:index',
            'cta': 'Send Enquiry',
        },
        {
            'title': 'Book a Viewing',
            'description': 'Schedule an in-person or virtual tour with an experienced advisor.',
            'icon': 'bi-calendar-event',
            'url_name': 'appointments:index',
            'cta': 'Request Viewing',
        },
        {
            'title': 'Sell or Let Property',
            'description': 'Request a free property valuation or submit your listing to our team.',
            'icon': 'bi-key',
            'url_name': 'seller_requests:index',
            'cta': 'Submit Listing',
        },
        {
            'title': 'Expert Advisors',
            'description': 'Connect with dedicated Morgan Homes specialists for local guidance.',
            'icon': 'bi-people',
            'url_name': 'agents:list',
            'cta': 'Meet Agents',
        },
    ]
    return render(
        request,
        'core/home.html',
        {
            'featured_properties': featured_properties,
            'categories': categories,
            'services_overview': services_overview,
            'total_active_properties': Property.objects.filter(is_active=True).count(),
            'total_agents': Agent.objects.filter(is_active=True).count(),
            'total_categories': Category.objects.filter(is_active=True).count(),
        },
    )


def about(request):
    """About Morgan Homes company page."""
    return render(
        request,
        'core/about.html',
        {
            'total_active_properties': Property.objects.filter(is_active=True).count(),
            'total_buy': Property.objects.filter(is_active=True, listing_type='buy').count(),
            'total_rent': Property.objects.filter(is_active=True, listing_type='rent').count(),
            'total_agents': Agent.objects.filter(is_active=True).count(),
        },
    )


def services(request):
    """Property Services page describing all Morgan Homes offerings."""
    service_list = [
        {
            'title': 'Residential & Commercial Buying',
            'icon': 'bi-house-door',
            'description': 'Discover verified listings for sale with transparent pricing, neighborhood details, and guided negotiations from search to closing.',
            'highlights': [
                'Verified active property listings',
                'Filter by category, budget, and bedrooms',
                'Dedicated buyer advisor support',
            ],
            'url_name': 'properties:buy',
            'cta': 'Explore Properties for Sale',
        },
        {
            'title': 'Rental & Leasing Solutions',
            'icon': 'bi-building',
            'description': 'Browse apartments, homes, and office spaces available to rent with clear monthly pricing and quick viewing coordination.',
            'highlights': [
                'Flexible short and long-term rentals',
                'Direct enquiries with leasing agents',
                'Streamlined viewing appointment booking',
            ],
            'url_name': 'properties:rent',
            'cta': 'Explore Properties for Rent',
        },
        {
            'title': 'Seller & Landlord Representation',
            'icon': 'bi-key',
            'description': 'Ready to sell or let your property? Submit a listing or valuation request and our team will prepare a tailored marketing plan.',
            'highlights': [
                'Market-based property valuations',
                'Listing preparation and photography',
                'Qualified buyer and tenant screening',
            ],
            'url_name': 'seller_requests:index',
            'cta': 'Request Listing / Valuation',
        },
        {
            'title': 'Viewing Appointments & Tours',
            'icon': 'bi-calendar2-check',
            'description': 'Schedule convenient in-person or virtual property tours coordinated directly with the assigned Morgan Homes agent.',
            'highlights': [
                'Confirmed tour slots with assigned agents',
                'Centralized viewing request tracking',
                'Fast rescheduling support',
            ],
            'url_name': 'appointments:index',
            'cta': 'Request a Viewing',
        },
        {
            'title': 'Property Enquiries & Advisory',
            'icon': 'bi-chat-dots',
            'description': 'Get reliable answers on floor plans, lease terms, financing readiness, and local market trends from our specialists.',
            'highlights': [
                'Direct enquiry submission per listing',
                'Prompt follow-up from our team',
                'Guidance for first-time buyers and tenants',
            ],
            'url_name': 'enquiries:index',
            'cta': 'Submit an Enquiry',
        },
        {
            'title': 'Ongoing Property Management',
            'icon': 'bi-shield-check',
            'description': 'Administrators and agents coordinate listings, customer enquiries, viewings, and portfolio updates from one platform.',
            'highlights': [
                'Centralized listing status management',
                'Coordinated agent assignment',
                'Transparent communication workflows',
            ],
            'url_name': 'core:contact',
            'cta': 'Contact Our Team',
        },
    ]
    return render(request, 'core/services.html', {'services': service_list})


def contact(request):
    """Contact page with company details and validated contact form."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            messages.success(
                request,
                f"Thank you, {form.cleaned_data['name']}! Your message has been received.",
            )
            return redirect('core:contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})
