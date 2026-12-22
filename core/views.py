from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm


def home(request):
    """Landing page showcasing Morgan Homes workflows."""
    modules = [
        {
            'title': 'Buy & Rent Properties',
            'description': 'Browse verified houses, apartments, villas, and commercial spaces.',
            'icon': 'bi-house-door',
            'url_name': 'properties:list',
        },
        {
            'title': 'Property Categories',
            'description': 'Filter homes by category such as Apartments, Villas, Plots, and Offices.',
            'icon': 'bi-grid',
            'url_name': 'categories:list',
        },
        {
            'title': 'Property Enquiries',
            'description': 'Submit direct enquiries about listings and track responses.',
            'icon': 'bi-envelope-paper',
            'url_name': 'enquiries:index',
        },
        {
            'title': 'Viewing Appointments',
            'description': 'Schedule convenient in-person or virtual property viewings.',
            'icon': 'bi-calendar-event',
            'url_name': 'appointments:index',
        },
        {
            'title': 'Sell or Let Property',
            'description': 'Sellers and landlords can request valuations and new listings.',
            'icon': 'bi-key',
            'url_name': 'seller_requests:index',
        },
        {
            'title': 'Trusted Agents',
            'description': 'Connect with experienced Morgan Homes real estate specialists.',
            'icon': 'bi-people',
            'url_name': 'agents:list',
        },
    ]
    return render(request, 'core/home.html', {'modules': modules})


def about(request):
    """About Morgan Homes page."""
    return render(request, 'core/about.html')


def contact(request):
    """Contact page with validated contact form."""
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
