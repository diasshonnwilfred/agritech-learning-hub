from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.templatetags.static import static
from django.urls import reverse
from django.utils.text import slugify

from .validators import validate_profile_image


DEFAULT_CROP_IMAGES = {
    'Cereal': 'https://images.unsplash.com/photo-1483871788521-4f224a86e166?auto=format&fit=crop&w=1200&q=80',
    'Pulse': 'https://images.unsplash.com/photo-1725972281307-bc3da61c7575?auto=format&fit=crop&w=1200&q=80',
    'Oilseed': 'https://plus.unsplash.com/premium_photo-1661963815989-35a225dda4e5?auto=format&fit=crop&w=1200&q=80',
    'Vegetable': 'https://images.unsplash.com/photo-1788122137592-ea63aa184102?auto=format&fit=crop&w=1200&q=80',
    'Fruit': 'https://images.unsplash.com/photo-1725972281307-bc3da61c7575?auto=format&fit=crop&w=1200&q=80',
    'Cash Crop': 'https://plus.unsplash.com/premium_photo-1661962692059-55d5a4319814?auto=format&fit=crop&w=1200&q=80',
    'Spice': 'https://images.unsplash.com/photo-1709412443558-2a83ec415748?auto=format&fit=crop&w=1200&q=80',
}


class Crop(models.Model):
    CROP_TYPE_CHOICES = [
        ('Cereal', 'Cereal'),
        ('Pulse', 'Pulse'),
        ('Oilseed', 'Oilseed'),
        ('Vegetable', 'Vegetable'),
        ('Fruit', 'Fruit'),
        ('Cash Crop', 'Cash Crop'),
        ('Spice', 'Spice'),
    ]
    SEASON_CHOICES = [
        ('Kharif', 'Kharif (Monsoon)'),
        ('Rabi', 'Rabi (Winter)'),
        ('Zaid', 'Zaid (Summer)'),
        ('Perennial', 'Perennial'),
        ('All-Season', 'All-Season'),
    ]
    SOIL_CHOICES = [
        ('Alluvial', 'Alluvial Soil'),
        ('Black Clay', 'Black Clay (Regur)'),
        ('Red Loam', 'Red Loamy Soil'),
        ('Sandy Loam', 'Sandy Loam'),
        ('Laterite', 'Laterite Soil'),
        ('Peaty', 'Peaty & Organic'),
    ]

    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    crop_type = models.CharField(max_length=40, choices=CROP_TYPE_CHOICES, default='Cereal')
    season = models.CharField(max_length=40, choices=SEASON_CHOICES, default='Kharif')
    soil_type = models.CharField(max_length=40, choices=SOIL_CHOICES, default='Alluvial')
    expected_yield = models.CharField(max_length=100, help_text='e.g. 4.8 tons/hectare')
    water_requirement = models.CharField(max_length=100, default='Moderate (500–700 mm)')
    ideal_temp = models.CharField(max_length=60, default='20°C – 30°C')
    image_url = models.URLField(max_length=500, blank=True)
    description = models.TextField()
    is_featured = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='crops')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_featured', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name) or 'crop'
            slug = base_slug
            counter = 1
            while Crop.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1
            self.slug = slug
        if not self.image_url:
            self.image_url = DEFAULT_CROP_IMAGES.get(
                self.crop_type,
                'https://images.unsplash.com/photo-1483871788521-4f224a86e166?auto=format&fit=crop&w=1200&q=80',
            )
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('crop_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return f'{self.name} ({self.season})'


class FarmingTip(models.Model):
    CATEGORY_CHOICES = [
        ('Soil Health', 'Soil Health'),
        ('Irrigation', 'Irrigation'),
        ('Pest Control', 'Pest Control'),
        ('Precision Tech', 'Precision Tech'),
        ('Organic Farming', 'Organic Farming'),
        ('Harvest & Storage', 'Harvest & Storage'),
    ]
    PRIORITY_CHOICES = [
        ('Essential', 'Essential'),
        ('Seasonal', 'Seasonal'),
        ('Advanced', 'Advanced'),
    ]

    title = models.CharField(max_length=160)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Soil Health')
    priority = models.CharField(max_length=30, choices=PRIORITY_CHOICES, default='Essential')
    summary = models.TextField()
    impact_metric = models.CharField(max_length=100, blank=True, help_text='e.g. Saves up to 35% irrigation water')
    image_url = models.URLField(max_length=500, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} [{self.category}]'


class AgriUpdate(models.Model):
    TAG_CHOICES = [
        ('Innovation', 'Innovation'),
        ('Sustainability', 'Sustainability'),
        ('Climate Advisory', 'Climate Advisory'),
        ('Policy & Grants', 'Policy & Grants'),
        ('Research', 'Research'),
    ]

    title = models.CharField(max_length=180)
    tag = models.CharField(max_length=40, choices=TAG_CHOICES, default='Innovation')
    summary = models.TextField()
    source = models.CharField(max_length=120, default='AgriTech Research Desk')
    published_date = models.DateField()
    image_url = models.URLField(max_length=500, blank=True)
    is_urgent = models.BooleanField(default=False)

    class Meta:
        ordering = ['-published_date']

    def __str__(self):
        return self.title


class FarmerRegistration(models.Model):
    farmer_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=25)
    location = models.CharField(max_length=150)
    crop_type = models.CharField(max_length=80)
    land_area = models.DecimalField(max_digits=8, decimal_places=2, help_text='Area in acres')
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-registered_at']

    def __str__(self):
        return f'{self.farmer_name} — {self.crop_type} ({self.location})'


class FieldPlot(models.Model):
    IRRIGATION_CHOICES = [
        ('Drip Irrigation', 'Drip Irrigation'),
        ('Sprinkler', 'Sprinkler System'),
        ('Subsurface Drip', 'Subsurface Drip'),
        ('Furrow', 'Furrow Irrigation'),
        ('Rainfed', 'Rainfed'),
    ]
    STATUS_CHOICES = [
        ('Optimal', 'Optimal'),
        ('Needs Water', 'Needs Water'),
        ('Harvesting Soon', 'Harvesting Soon'),
        ('Soil Prep', 'Soil Prep'),
    ]

    plot_name = models.CharField(max_length=120)
    location = models.CharField(max_length=140)
    area_hectares = models.DecimalField(max_digits=7, decimal_places=2)
    crop = models.ForeignKey(Crop, null=True, blank=True, on_delete=models.SET_NULL, related_name='field_plots')
    irrigation_method = models.CharField(max_length=40, choices=IRRIGATION_CHOICES, default='Drip Irrigation')
    soil_moisture_pct = models.PositiveIntegerField(default=58)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='Optimal')
    owner = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='field_plots')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return f'{self.plot_name} ({self.area_hectares} ha)'


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True,
        validators=[validate_profile_image],
        help_text='Upload a JPG, JPEG, or PNG image up to 2 MB.',
    )
    bio = models.TextField(blank=True, max_length=400)
    location = models.CharField(max_length=120, blank=True)
    specialty = models.CharField(max_length=120, blank=True, help_text='e.g. Organic Horticulture, Precision Irrigation')
    updated_at = models.DateTimeField(auto_now=True)

    def get_avatar_url(self):
        if self.avatar and hasattr(self.avatar, 'url'):
            return self.avatar.url
        return static('images/default-avatar.svg')

    def delete_avatar_file(self):
        if self.avatar:
            storage = self.avatar.storage
            name = self.avatar.name
            if name and storage.exists(name):
                storage.delete(name)
            self.avatar = None

    def __str__(self):
        return f'Profile: {self.user.username}'


@receiver(post_save, sender=User)
def ensure_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.get_or_create(user=instance)


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.subject} — {self.name}'
