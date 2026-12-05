import io
import json
import shutil
import tempfile
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .indian_agriculture_data import INDIAN_AGRICULTURE_TYPES
from .models import ContactMessage, Crop, FarmerRegistration, FarmingTip, UserProfile


def make_test_image(fmt='PNG', size=(64, 64), color=(82, 183, 136), filename='avatar.png'):
    buf = io.BytesIO()
    Image.new('RGB', size, color=color).save(buf, format=fmt)
    buf.seek(0)
    ctype = 'image/png' if fmt == 'PNG' else 'image/jpeg'
    return SimpleUploadedFile(filename, buf.read(), content_type=ctype)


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
        # Create additional crops & tips to exercise multi-page pagination
        for i in range(1, 9):
            Crop.objects.create(
                name=f'Paginated Crop {i}',
                crop_type='Pulse' if i % 2 == 0 else 'Cereal',
                season='Kharif' if i % 2 == 0 else 'Rabi',
                soil_type='Red Loam',
                expected_yield=f'{2 + i * 0.2:.1f} tons/hectare',
                description=f'Pagination dataset item {i}.',
            )
            FarmingTip.objects.create(
                title=f'Farming Tip {i}',
                category='Irrigation' if i % 2 == 0 else 'Soil Health',
                priority='Essential',
                summary=f'Practical agronomy tip number {i}.',
            )

    def test_public_pages_status(self):
        for url_name in [
            'home',
            'about',
            'solutions_hub',
            'resources_hub',
            'contact',
            'experiments_index',
            'exp1_html_css',
            'exp2_js_validation',
            'exp3_django_admin',
            'exp4_django_templates',
            'agriculture_knowledge',
            'exp5_crop_list',
            'exp6_auth',
            'records_explorer',
            'exp8_pagination',
            'deployment_overview',
            'exp9_deployment',
            'login',
            'signup',
        ]:
            resp = self.client.get(reverse(url_name))
            self.assertEqual(resp.status_code, 200, f'Failed on {url_name}')

    def test_twelve_indian_agriculture_types_rendered(self):
        self.assertEqual(len(INDIAN_AGRICULTURE_TYPES), 12)
        resp = self.client.get(reverse('exp4_django_templates'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Explore the Diverse Farming Practices of India')
        for item in INDIAN_AGRICULTURE_TYPES:
            self.assertContains(resp, item['name'])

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

        delete_resp = self.client.post(reverse('exp5_crop_delete', args=[soy.pk]))
        self.assertRedirects(delete_resp, reverse('exp5_crop_list'))
        self.assertFalse(Crop.objects.filter(pk=soy.pk).exists())

    def test_exp6_auth_and_protected_dashboard(self):
        dash_anon = self.client.get(reverse('dashboard'))
        self.assertEqual(dash_anon.status_code, 302)
        self.assertIn('/accounts/login/', dash_anon.url)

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

        valid_signup = self.client.post(reverse('signup'), {
            'first_name': 'Sam',
            'last_name': 'Green',
            'username': 'samgreen',
            'email': 'sam@green.org',
            'password1': 'VerdantFields@2026',
            'password2': 'VerdantFields@2026',
        })
        self.assertRedirects(valid_signup, reverse('dashboard'))
        self.assertTrue(UserProfile.objects.filter(user__username='samgreen').exists())

        dash_auth = self.client.get(reverse('dashboard'))
        self.assertEqual(dash_auth.status_code, 200)

        logout_resp = self.client.post(reverse('logout'))
        self.assertRedirects(logout_resp, reverse('home'))

    def test_lab7_profile_image_upload_validation_and_removal(self):
        temp_media = tempfile.mkdtemp()
        try:
            with override_settings(MEDIA_ROOT=temp_media):
                # Unauthenticated redirect
                anon = self.client.get(reverse('profile'))
                self.assertEqual(anon.status_code, 302)

                self.client.force_login(self.farmer)
                resp = self.client.get(reverse('profile'))
                self.assertEqual(resp.status_code, 200)
                self.assertContains(resp, 'default-avatar.svg')

                # Reject non-image spoofed extension
                bad_ext = SimpleUploadedFile('notes.txt', b'not an image', content_type='text/plain')
                resp_bad_ext = self.client.post(reverse('profile'), {'avatar': bad_ext, 'location': 'Pune'})
                self.assertEqual(resp_bad_ext.status_code, 200)
                self.farmer.profile.refresh_from_db()
                self.assertFalse(self.farmer.profile.avatar)

                # Reject fake jpg binary
                fake_jpg = SimpleUploadedFile('spoof.jpg', b'plain text pretending to be jpg', content_type='image/jpeg')
                resp_fake = self.client.post(reverse('profile'), {'avatar': fake_jpg, 'location': 'Pune'})
                self.assertEqual(resp_fake.status_code, 200)
                self.farmer.profile.refresh_from_db()
                self.assertFalse(self.farmer.profile.avatar)

                # Reject oversized (>2MB) image
                big_payload = b'x' * (2 * 1024 * 1024 + 50)
                big_file = SimpleUploadedFile('huge.png', big_payload, content_type='image/png')
                resp_big = self.client.post(reverse('profile'), {'avatar': big_file, 'location': 'Pune'})
                self.assertEqual(resp_big.status_code, 200)
                self.farmer.profile.refresh_from_db()
                self.assertFalse(self.farmer.profile.avatar)

                # Accept valid PNG upload
                valid_png = make_test_image(fmt='PNG', filename='farmer_photo.png')
                resp_ok = self.client.post(reverse('profile'), {
                    'avatar': valid_png,
                    'location': 'Nashik, MH',
                    'specialty': 'Organic Horticulture',
                    'bio': 'Testing profile upload.',
                })
                self.assertRedirects(resp_ok, reverse('profile'))
                self.farmer.profile.refresh_from_db()
                self.assertTrue(bool(self.farmer.profile.avatar))
                first_name = self.farmer.profile.avatar.name

                # Replace with valid JPEG
                valid_jpg = make_test_image(fmt='JPEG', filename='new_photo.jpg')
                resp_replace = self.client.post(reverse('profile'), {
                    'avatar': valid_jpg,
                    'location': 'Nashik, MH',
                })
                self.assertRedirects(resp_replace, reverse('profile'))
                self.farmer.profile.refresh_from_db()
                self.assertNotEqual(self.farmer.profile.avatar.name, first_name)

                # Remove avatar restores default
                resp_rm = self.client.post(reverse('profile_remove_avatar'))
                self.assertRedirects(resp_rm, reverse('profile'))
                self.farmer.profile.refresh_from_db()
                self.assertFalse(self.farmer.profile.avatar)
        finally:
            shutil.rmtree(temp_media, ignore_errors=True)

    def test_lab8_pagination_and_edge_cases(self):
        # Page 1 with 4 per page
        r1 = self.client.get(reverse('records_explorer'), {'dataset': 'crops', 'per_page': 4, 'page': 1})
        self.assertEqual(r1.status_code, 200)
        self.assertEqual(len(r1.context['page_obj']), 4)

        # Page 2 preserves per_page and season filter
        r2 = self.client.get(reverse('records_explorer'), {'dataset': 'crops', 'per_page': 4, 'season': 'Rabi', 'page': 2})
        self.assertEqual(r2.status_code, 200)
        self.assertIn('season=Rabi', r2.context['base_query_string'])

        # Invalid page string handled cleanly
        r_bad = self.client.get(reverse('records_explorer'), {'dataset': 'crops', 'page': 'notanumber'})
        self.assertEqual(r_bad.status_code, 200)
        self.assertEqual(r_bad.context['page_obj'].number, 1)
        self.assertIsNotNone(r_bad.context['page_notice'])

        # Out of range page falls back to last page cleanly
        r_oob = self.client.get(reverse('records_explorer'), {'dataset': 'crops', 'per_page': 4, 'page': 9999})
        self.assertEqual(r_oob.status_code, 200)
        self.assertEqual(r_oob.context['page_obj'].number, r_oob.context['paginator'].num_pages)

        # Tips dataset pagination
        r_tips = self.client.get(reverse('records_explorer'), {'dataset': 'tips', 'per_page': 4, 'page': 2})
        self.assertEqual(r_tips.status_code, 200)

    def test_contact_form_submission(self):
        resp = self.client.post(reverse('contact'), {
            'name': 'Anita Verma',
            'email': 'anita@agritech.org',
            'subject': 'Soil Testing Question',
            'message': 'How often should alluvial plots be tested for nitrogen?',
        })
        self.assertRedirects(resp, reverse('contact'))
        self.assertTrue(ContactMessage.objects.filter(email='anita@agritech.org').exists())

    def test_admin_accessible_by_superuser(self):
        self.client.force_login(self.admin)
        resp = self.client.get('/admin/')
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'AgriTech Learning Hub')
