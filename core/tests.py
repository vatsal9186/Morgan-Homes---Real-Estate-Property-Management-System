from decimal import Decimal

from django.apps import apps
from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from agents.models import Agent
from categories.models import Category
from properties.models import Property


class Week1SetupTests(TestCase):
    """Verify project configuration, routes, forms, and access control."""

    def test_required_apps_and_directories_configured(self):
        required_apps = [
            'core',
            'accounts',
            'properties',
            'categories',
            'enquiries',
            'appointments',
            'seller_requests',
            'agents',
            'administration',
            'rest_framework',
        ]
        for app_name in required_apps:
            self.assertTrue(apps.is_installed(app_name), f'{app_name} is not installed')

        self.assertEqual(settings.DATABASES['default']['ENGINE'], 'django.db.backends.sqlite3')
        self.assertTrue((settings.BASE_DIR / 'templates').is_dir())
        self.assertTrue((settings.BASE_DIR / 'static').is_dir())
        self.assertTrue((settings.BASE_DIR / 'media').is_dir())

    def test_public_pages_return_200_and_responsive_markup(self):
        public_urls = [
            reverse('core:home'),
            reverse('core:about'),
            reverse('core:services'),
            reverse('core:contact'),
            reverse('accounts:login'),
            reverse('accounts:register'),
            reverse('properties:list'),
            reverse('properties:buy'),
            reverse('properties:rent'),
            reverse('categories:list'),
            reverse('enquiries:index'),
            reverse('seller_requests:index'),
            reverse('agents:list'),
        ]
        for url in public_urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, f'Failed URL: {url}')
            self.assertContains(response, '<!DOCTYPE html>')
            self.assertContains(response, 'name="viewport"')
            self.assertContains(response, 'navbar-toggler')

    def test_contact_form_success_and_validation(self):
        url = reverse('core:contact')
        response = self.client.post(
            url,
            {
                'name': 'Alex Morgan',
                'email': 'alex@example.com',
                'subject': 'Viewing question',
                'message': 'I would like more details about properties for rent.',
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Thank you, Alex Morgan!')

        bad_response = self.client.post(
            url,
            {'name': '', 'email': 'not-an-email', 'subject': '', 'message': 'short'},
        )
        self.assertEqual(bad_response.status_code, 200)
        form = bad_response.context['form']
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)
        self.assertIn('email', form.errors)
        self.assertIn('subject', form.errors)
        self.assertIn('message', form.errors)

    def test_register_and_login_validation(self):
        register_url = reverse('accounts:register')
        bad_reg = self.client.post(
            register_url,
            {
                'username': 'newuser',
                'email': '',
                'password1': 'StrongPass123!',
                'password2': 'DifferentPass123!',
            },
        )
        self.assertEqual(bad_reg.status_code, 200)
        self.assertFalse(bad_reg.context['form'].is_valid())

        ok_reg = self.client.post(
            register_url,
            {
                'username': 'buyer_demo',
                'email': 'buyer@example.com',
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            },
            follow=True,
        )
        self.assertEqual(ok_reg.status_code, 200)
        self.assertTrue(User.objects.filter(username='buyer_demo').exists())
        self.assertContains(ok_reg, 'buyer_demo')

    def test_access_permissions(self):
        protected_urls = [
            reverse('accounts:profile'),
            reverse('appointments:index'),
            reverse('administration:dashboard'),
        ]
        for url in protected_urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse('accounts:login'), response['Location'])

        customer = User.objects.create_user(
            username='customer', email='customer@example.com', password='CustomerPass123!'
        )
        self.client.force_login(customer)
        self.assertEqual(self.client.get(reverse('accounts:profile')).status_code, 200)
        self.assertEqual(self.client.get(reverse('appointments:index')).status_code, 200)
        self.assertEqual(self.client.get(reverse('administration:dashboard')).status_code, 403)

        staff = User.objects.create_user(
            username='admin_user',
            email='admin@example.com',
            password='AdminPass123!',
            is_staff=True,
        )
        self.client.force_login(staff)
        self.assertEqual(self.client.get(reverse('administration:dashboard')).status_code, 200)


class Week2PublicDiscoveryTests(TestCase):
    """Verify Week 2 public discovery pages, filters, and active-only visibility."""

    @classmethod
    def setUpTestData(cls):
        cls.cat_house = Category.objects.create(name='Houses', slug='houses', is_active=True)
        cls.cat_apt = Category.objects.create(name='Apartments', slug='apartments', is_active=True)
        cls.cat_hidden = Category.objects.create(name='Archived', slug='archived', is_active=False)

        cls.agent_active = Agent.objects.create(
            full_name='Sarah Jenkins',
            slug='sarah-jenkins',
            email='sarah@example.com',
            phone='555-0101',
            is_active=True,
        )
        cls.agent_hidden = Agent.objects.create(
            full_name='Former Agent',
            slug='former-agent',
            email='former@example.com',
            phone='555-0199',
            is_active=False,
        )

        cls.buy_prop = Property.objects.create(
            title='Oakridge Family Home',
            slug='oakridge-family-home',
            category=cls.cat_house,
            agent=cls.agent_active,
            listing_type='buy',
            status='available',
            price=Decimal('450000.00'),
            city='Metro City',
            neighborhood='Oakridge',
            bedrooms=4,
            bathrooms=3,
            area_sqft=2400,
            description='Spacious family home.',
            is_featured=True,
            is_active=True,
        )
        cls.rent_prop = Property.objects.create(
            title='Downtown Loft',
            slug='downtown-loft',
            category=cls.cat_apt,
            agent=cls.agent_active,
            listing_type='rent',
            status='available',
            price=Decimal('2200.00'),
            city='Metro City',
            neighborhood='Downtown',
            bedrooms=2,
            bathrooms=2,
            area_sqft=1100,
            description='Modern downtown apartment.',
            is_featured=False,
            is_active=True,
        )
        cls.inactive_prop = Property.objects.create(
            title='Draft Secret Listing',
            slug='draft-secret-listing',
            category=cls.cat_house,
            agent=cls.agent_active,
            listing_type='buy',
            status='available',
            price=Decimal('999000.00'),
            city='Hidden',
            bedrooms=5,
            bathrooms=4,
            area_sqft=4000,
            description='Should not be publicly visible.',
            is_active=False,
        )

    def test_buy_and_rent_pages_show_matching_active_listings(self):
        buy_res = self.client.get(reverse('properties:buy'))
        self.assertEqual(buy_res.status_code, 200)
        self.assertContains(buy_res, self.buy_prop.title)
        self.assertNotContains(buy_res, self.rent_prop.title)
        self.assertNotContains(buy_res, self.inactive_prop.title)

        rent_res = self.client.get(reverse('properties:rent'))
        self.assertEqual(rent_res.status_code, 200)
        self.assertContains(rent_res, self.rent_prop.title)
        self.assertNotContains(rent_res, self.buy_prop.title)
        self.assertNotContains(rent_res, self.inactive_prop.title)

    def test_property_search_filters_and_invalid_inputs(self):
        # Valid combined filter
        res = self.client.get(
            reverse('properties:list'),
            {'purpose': 'buy', 'q': 'Oakridge', 'category': 'houses', 'min_price': '300000', 'bedrooms': '3'},
        )
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, self.buy_prop.title)
        self.assertNotContains(res, self.rent_prop.title)

        # Invalid numeric and purpose inputs handled gracefully without 500
        bad_res = self.client.get(
            reverse('properties:list'),
            {'purpose': 'swap', 'min_price': 'abc', 'max_price': '-100', 'bedrooms': 'two'},
        )
        self.assertEqual(bad_res.status_code, 200)
        self.assertContains(bad_res, 'Invalid listing purpose ignored')
        self.assertContains(bad_res, 'Minimum price must be a valid number')
        self.assertContains(bad_res, 'Maximum price cannot be negative')
        self.assertContains(bad_res, 'Bedrooms filter must be a whole number')

        # Min greater than max warning
        range_res = self.client.get(
            reverse('properties:list'),
            {'min_price': '500000', 'max_price': '100000'},
        )
        self.assertEqual(range_res.status_code, 200)
        self.assertContains(range_res, 'Minimum price is greater than maximum price')

    def test_property_detail_active_vs_inactive(self):
        ok_res = self.client.get(reverse('properties:detail', kwargs={'slug': self.buy_prop.slug}))
        self.assertEqual(ok_res.status_code, 200)
        self.assertContains(ok_res, self.buy_prop.title)
        self.assertContains(ok_res, 'Enquire About This Property')
        self.assertContains(ok_res, 'Request a Viewing')
        self.assertContains(ok_res, self.agent_active.full_name)

        hidden_res = self.client.get(
            reverse('properties:detail', kwargs={'slug': self.inactive_prop.slug})
        )
        self.assertEqual(hidden_res.status_code, 404)

    def test_home_categories_agents_hide_inactive_records(self):
        home_res = self.client.get(reverse('core:home'))
        self.assertEqual(home_res.status_code, 200)
        self.assertContains(home_res, self.buy_prop.title)
        self.assertNotContains(home_res, self.inactive_prop.title)

        cat_res = self.client.get(reverse('categories:list'))
        self.assertEqual(cat_res.status_code, 200)
        self.assertContains(cat_res, self.cat_house.name)
        self.assertNotContains(cat_res, self.cat_hidden.name)

        agent_res = self.client.get(reverse('agents:list'))
        self.assertEqual(agent_res.status_code, 200)
        self.assertContains(agent_res, self.agent_active.full_name)
        self.assertNotContains(agent_res, self.agent_hidden.full_name)
