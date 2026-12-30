from decimal import Decimal

from django.core.management.base import BaseCommand

from agents.models import Agent
from categories.models import Category
from properties.models import Property


class Command(BaseCommand):
    help = 'Seed sample categories, agents, and properties for Morgan Homes (idempotent).'

    def handle(self, *args, **options):
        categories_data = [
            {
                'name': 'Apartments',
                'slug': 'apartments',
                'description': 'Modern city apartments and penthouses close to transit and amenities.',
                'icon': 'bi-buildings',
            },
            {
                'name': 'Houses',
                'slug': 'houses',
                'description': 'Detached and semi-detached family homes in established neighborhoods.',
                'icon': 'bi-house-door',
            },
            {
                'name': 'Villas',
                'slug': 'villas',
                'description': 'Spacious luxury villas with private gardens and premium finishes.',
                'icon': 'bi-house-heart',
            },
            {
                'name': 'Commercial',
                'slug': 'commercial',
                'description': 'Office suites and retail spaces in high-visibility business districts.',
                'icon': 'bi-briefcase',
            },
            {
                'name': 'Land Plots',
                'slug': 'land-plots',
                'description': 'Residential and investment land parcels ready for development.',
                'icon': 'bi-map',
            },
        ]

        categories = {}
        for data in categories_data:
            obj, _ = Category.objects.get_or_create(slug=data['slug'], defaults=data)
            categories[data['slug']] = obj

        agents_data = [
            {
                'full_name': 'Sarah Jenkins',
                'slug': 'sarah-jenkins',
                'role': 'Senior Sales Advisor',
                'email': 'sarah.jenkins@morganhomes.example',
                'phone': '+1 (555) 201-4401',
                'specialties': 'Family Homes, Luxury Villas',
                'bio': 'Over 10 years helping families buy and sell residential properties across the metro area.',
            },
            {
                'full_name': 'David Patel',
                'slug': 'david-patel',
                'role': 'Leasing Specialist',
                'email': 'david.patel@morganhomes.example',
                'phone': '+1 (555) 201-4402',
                'specialties': 'City Apartments, Long-term Rentals',
                'bio': 'Specializes in matching tenants and landlords with flexible leasing solutions.',
            },
            {
                'full_name': 'Elena Rodriguez',
                'slug': 'elena-rodriguez',
                'role': 'Commercial Property Advisor',
                'email': 'elena.rodriguez@morganhomes.example',
                'phone': '+1 (555) 201-4403',
                'specialties': 'Office Spaces, Retail, Investment',
                'bio': 'Guides business owners and investors toward high-value commercial locations.',
            },
            {
                'full_name': 'Michael Brooks',
                'slug': 'michael-brooks',
                'role': 'Property Valuation Advisor',
                'email': 'michael.brooks@morganhomes.example',
                'phone': '+1 (555) 201-4404',
                'specialties': 'Valuations, Seller Representation',
                'bio': 'Provides accurate market appraisals and tailored marketing plans for sellers.',
            },
        ]

        agents = {}
        for data in agents_data:
            obj, _ = Agent.objects.get_or_create(slug=data['slug'], defaults=data)
            agents[data['slug']] = obj

        properties_data = [
            {
                'title': 'Skyline 2-Bedroom Apartment',
                'slug': 'skyline-2-bedroom-apartment',
                'category': categories['apartments'],
                'agent': agents['david-patel'],
                'listing_type': 'rent',
                'status': 'available',
                'price': Decimal('2250.00'),
                'city': 'Metro City',
                'neighborhood': 'Downtown',
                'address': '120 Harbor View Blvd, Apt 14B',
                'bedrooms': 2,
                'bathrooms': 2,
                'area_sqft': 1120,
                'description': 'Bright corner apartment featuring floor-to-ceiling windows, modern kitchen appliances, balcony views, and building gym access.',
                'is_featured': True,
                'is_active': True,
            },
            {
                'title': 'Oakridge Family Home',
                'slug': 'oakridge-family-home',
                'category': categories['houses'],
                'agent': agents['sarah-jenkins'],
                'listing_type': 'buy',
                'status': 'available',
                'price': Decimal('485000.00'),
                'city': 'Metro City',
                'neighborhood': 'Oakridge',
                'address': '42 Maple Lane',
                'bedrooms': 4,
                'bathrooms': 3,
                'area_sqft': 2450,
                'description': 'Well-maintained 4-bedroom family home with a landscaped backyard, open-plan living area, attached garage, and top-rated nearby schools.',
                'is_featured': True,
                'is_active': True,
            },
            {
                'title': 'Palm Court Garden Villa',
                'slug': 'palm-court-garden-villa',
                'category': categories['villas'],
                'agent': agents['sarah-jenkins'],
                'listing_type': 'buy',
                'status': 'available',
                'price': Decimal('890000.00'),
                'city': 'Bayview',
                'neighborhood': 'Palm Estates',
                'address': '9 Palm Court',
                'bedrooms': 5,
                'bathrooms': 4,
                'area_sqft': 3800,
                'description': 'Architectural 5-bedroom villa featuring a private courtyard garden, double-height living room, chef kitchen, and dedicated study.',
                'is_featured': True,
                'is_active': True,
            },
            {
                'title': 'Central Plaza Office Suite',
                'slug': 'central-plaza-office-suite',
                'category': categories['commercial'],
                'agent': agents['elena-rodriguez'],
                'listing_type': 'rent',
                'status': 'available',
                'price': Decimal('4600.00'),
                'city': 'Metro City',
                'neighborhood': 'Business District',
                'address': '300 Central Plaza, Floor 7',
                'bedrooms': 0,
                'bathrooms': 2,
                'area_sqft': 1850,
                'description': 'Move-in-ready office suite with reception area, conference room, private offices, high-speed fiber connectivity, and underground parking.',
                'is_featured': False,
                'is_active': True,
            },
            {
                'title': 'Riverside Townhouse',
                'slug': 'riverside-townhouse',
                'category': categories['houses'],
                'agent': agents['michael-brooks'],
                'listing_type': 'buy',
                'status': 'available',
                'price': Decimal('365000.00'),
                'city': 'Riverbend',
                'neighborhood': 'East Quay',
                'address': '78 River Walk',
                'bedrooms': 3,
                'bathrooms': 2,
                'area_sqft': 1760,
                'description': 'Contemporary townhouse steps from the riverside trail, offering a sunlit dining space, private patio, and low-maintenance exterior.',
                'is_featured': False,
                'is_active': True,
            },
            {
                'title': 'Parkside Studio Loft',
                'slug': 'parkside-studio-loft',
                'category': categories['apartments'],
                'agent': agents['david-patel'],
                'listing_type': 'rent',
                'status': 'available',
                'price': Decimal('1450.00'),
                'city': 'Metro City',
                'neighborhood': 'Midtown',
                'address': '55 Green Park Ave, Unit 3C',
                'bedrooms': 1,
                'bathrooms': 1,
                'area_sqft': 680,
                'description': 'Efficient open-concept loft overlooking Green Park with exposed brick accents, in-unit laundry, and quick subway access.',
                'is_featured': False,
                'is_active': True,
            },
            {
                'title': 'Hidden Draft Listing (Inactive)',
                'slug': 'hidden-draft-listing-inactive',
                'category': categories['land-plots'],
                'agent': agents['michael-brooks'],
                'listing_type': 'buy',
                'status': 'available',
                'price': Decimal('150000.00'),
                'city': 'Hillside',
                'neighborhood': 'North Ridge',
                'address': 'Plot 12',
                'bedrooms': 0,
                'bathrooms': 0,
                'area_sqft': 5000,
                'description': 'Draft listing used to confirm inactive records do not appear on public pages.',
                'is_featured': False,
                'is_active': False,
            },
        ]

        created_count = 0
        for data in properties_data:
            _, created = Property.objects.get_or_create(slug=data['slug'], defaults=data)
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Seed complete: {len(categories)} categories, {len(agents)} agents, {created_count} new properties added.'
            )
        )
