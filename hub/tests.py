import json
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Crop, FarmerRegistration, FieldPlot


class AgriTechHubTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = User.objects.create_superuser('testadmin', 'admin@test.org', 'AgriAdmin@2026')
        cls.farmer = User.objects.create_user('testfarmer', 'farmer@test.org', 'Harvest@2026')
        cls.crop = Crop.objects.create(
            name='Test Golden Wheat',
            crop_type='Cereal',
            season='Rabi',
            soil_type='Alluvial',
            expected_yield='5.2 tons/hectare',
            description='Test wheat variety for unit verification.',
            is_featured=True,
        )

    def test_public_pages_status(self):
        for url_name in [
            'home',
            'about',
            'experiments_index',
            'exp1_html_css',
            'exp2_js_validation',
            'exp3_django_admin',
            'exp4_django_templates',
            'exp5_crop_list',
            'exp6_auth',
            'login',
            'signup',
        ]:
            resp = self.client.get(reverse(url_name))
            self.assertEqual(resp.status_code, 200, f'Failed on {url_name}')

    def test_search_and_crop_detail(self):
        resp = self.client.get(reverse('search'), {'q': 'Wheat'})
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Test Golden Wheat')

        detail_resp = self.client.get(self.crop.get_absolute_url())
        self.assertEqual(detail_resp.status_code, 200)
        self.assertContains(detail_resp, '5.2 tons/hectare')

    def test_exp2_api_validation_and_persistence(self):
        bad_resp = self.client.post(
            reverse('exp2_register_api'),
            data=json.dumps({'farmer_name': 'A', 'email': 'bad', 'phone': '123', 'location': '', 'crop_type': '', 'land_area': '-5'}),
            content_type='application/json',
        )
        self.assertEqual(bad_resp.status_code, 400)

        good_resp = self.client.post(
            reverse('exp2_register_api'),
            data=json.dumps({
                'farmer_name': 'Rohan Kulkarni',
                'email': 'rohan@farms.org',
                'phone': '+91 9876543210',
                'location': 'Satara, MH',
                'crop_type': 'Wheat',
                'land_area': '7.5',
            }),
            content_type='application/json',
        )
        self.assertEqual(good_resp.status_code, 200)
        self.assertTrue(FarmerRegistration.objects.filter(email='rohan@farms.org').exists())

    def test_exp5_crud_lifecycle(self):
        # Create
        create_resp = self.client.post(reverse('exp5_crop_create'), {
            'name': 'Organic Soybeans',
            'crop_type': 'Oilseed',
            'season': 'Kharif',
            'soil_type': 'Black Clay',
            'expected_yield': '3.1 tons/hectare',
            'water_requirement': 'Moderate (500 mm)',
            'ideal_temp': '20°C – 30°C',
            'description': 'High-protein nitrogen-fixing oilseed.',
            'is_featured': 'on',
        })
        self.assertRedirects(create_resp, reverse('exp5_crop_list'))
        soy = Crop.objects.get(name='Organic Soybeans')

        # Update
        update_resp = self.client.post(reverse('exp5_crop_update', args=[soy.pk]), {
            'name': 'Organic Soybeans Improved',
            'crop_type': 'Oilseed',
            'season': 'Kharif',
            'soil_type': 'Black Clay',
            'expected_yield': '3.5 tons/hectare',
            'water_requirement': 'Moderate (500 mm)',
            'ideal_temp': '20°C – 30°C',
            'description': 'Updated description.',
        })
        self.assertRedirects(update_resp, reverse('exp5_crop_list'))
        soy.refresh_from_db()
        self.assertEqual(soy.expected_yield, '3.5 tons/hectare')

        # Delete
        delete_resp = self.client.post(reverse('exp5_crop_delete', args=[soy.pk]))
        self.assertRedirects(delete_resp, reverse('exp5_crop_list'))
        self.assertFalse(Crop.objects.filter(pk=soy.pk).exists())

    def test_exp6_auth_and_protected_dashboard(self):
        # Unauthenticated access redirects to login
        dash_anon = self.client.get(reverse('dashboard'))
        self.assertEqual(dash_anon.status_code, 302)
        self.assertIn('/accounts/login/', dash_anon.url)

        # Weak password rejected on signup
        weak_signup = self.client.post(reverse('signup'), {
            'first_name': 'Sam',
            'last_name': 'Green',
            'username': 'samgreen',
            'email': 'sam@green.org',
            'password1': '123456',
            'password2': '123456',
        })
        self.assertEqual(weak_signup.status_code, 200)
        self.assertFalse(User.objects.filter(username='samgreen').exists())

        # Valid signup logs in and accesses dashboard
        valid_signup = self.client.post(reverse('signup'), {
            'first_name': 'Sam',
            'last_name': 'Green',
            'username': 'samgreen',
            'email': 'sam@green.org',
            'password1': 'VerdantFields@2026',
            'password2': 'VerdantFields@2026',
        })
        self.assertRedirects(valid_signup, reverse('dashboard'))

        dash_auth = self.client.get(reverse('dashboard'))
        self.assertEqual(dash_auth.status_code, 200)

        # Logout
        logout_resp = self.client.post(reverse('logout'))
        self.assertRedirects(logout_resp, reverse('home'))

    def test_admin_accessible_by_superuser(self):
        self.client.force_login(self.admin)
        resp = self.client.get('/admin/')
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'AgriTech Learning Hub')
