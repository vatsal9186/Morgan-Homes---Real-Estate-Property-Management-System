from django.apps import apps
from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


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
            reverse('core:contact'),
            reverse('accounts:login'),
            reverse('accounts:register'),
            reverse('properties:list'),
            reverse('categories:list'),
            reverse('enquiries:index'),
            reverse('seller_requests:index'),
            reverse('agents:list'),
        ]
        for url in public_urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, f'Failed URL: {url}')
            self.assertContains(response, 'name="viewport"')
            self.assertContains(response, 'navbar-toggler')

    def test_property_filter_query_params(self):
        response = self.client.get(reverse('properties:list'), {'purpose': 'buy', 'q': 'Downtown'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Purpose: Buy')
        self.assertContains(response, 'Downtown')

    def test_contact_form_success_and_validation(self):
        url = reverse('core:contact')
        # Valid submission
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

        # Invalid/missing inputs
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
        # Invalid registration (missing email & mismatched password)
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

        # Valid registration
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
        # Anonymous users are redirected to login
        for url in protected_urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse('accounts:login'), response['Location'])

        # Regular customer can access profile and appointments, but NOT administration
        customer = User.objects.create_user(
            username='customer', email='customer@example.com', password='CustomerPass123!'
        )
        self.client.force_login(customer)
        self.assertEqual(self.client.get(reverse('accounts:profile')).status_code, 200)
        self.assertEqual(self.client.get(reverse('appointments:index')).status_code, 200)
        self.assertEqual(self.client.get(reverse('administration:dashboard')).status_code, 403)

        # Staff user can access administration dashboard
        staff = User.objects.create_user(
            username='admin_user',
            email='admin@example.com',
            password='AdminPass123!',
            is_staff=True,
        )
        self.client.force_login(staff)
        self.assertEqual(self.client.get(reverse('administration:dashboard')).status_code, 200)
