from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from hub.models import AgriUpdate, Crop, FarmerRegistration, FarmingTip, FieldPlot


class Command(BaseCommand):
    help = 'Seed AgriTech Learning Hub with realistic crops, tips, updates, users, and field plots.'

    def handle(self, *args, **options):
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@agritechhub.org',
                'first_name': 'AgriTech',
                'last_name': 'Administrator',
                'is_staff': True,
                'is_superuser': True,
            },
        )
        if created:
            admin_user.set_password('AgriAdmin@2026')
            admin_user.save()

        demo_user, created = User.objects.get_or_create(
            username='farmer_demo',
            defaults={
                'email': 'demo.farmer@agritechhub.org',
                'first_name': 'Aarav',
                'last_name': 'Patel',
            },
        )
        if created:
            demo_user.set_password('Harvest@2026')
            demo_user.save()

        crops_data = [
            {
                'name': 'Basmati Rice (Pusa 1121)',
                'crop_type': 'Cereal',
                'season': 'Kharif',
                'soil_type': 'Alluvial',
                'expected_yield': '4.8 tons/hectare',
                'water_requirement': 'High (1,100–1,400 mm)',
                'ideal_temp': '22°C – 32°C',
                'image_url': 'https://images.unsplash.com/photo-1709412443558-2a83ec415748?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Long-grain aromatic rice thriving in fertile alluvial plains with Alternate Wetting and Drying (AWD) '
                    'sensor-guided irrigation to cut methane emissions and conserve up to 25% water.'
                ),
                'is_featured': True,
            },
            {
                'name': 'Winter Durum Wheat (HD-3226)',
                'crop_type': 'Cereal',
                'season': 'Rabi',
                'soil_type': 'Alluvial',
                'expected_yield': '5.6 tons/hectare',
                'water_requirement': 'Moderate (450–600 mm)',
                'ideal_temp': '14°C – 24°C',
                'image_url': 'https://images.unsplash.com/photo-1483871788521-4f224a86e166?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'High-protein, rust-resistant winter wheat cultivar well suited to precision nitrogen top-dressing '
                    'guided by NDVI drone imagery and zero-tillage seeding.'
                ),
                'is_featured': True,
            },
            {
                'name': 'Sweet Hybrid Maize',
                'crop_type': 'Cereal',
                'season': 'Kharif',
                'soil_type': 'Red Loam',
                'expected_yield': '7.2 tons/hectare',
                'water_requirement': 'Moderate (500–750 mm)',
                'ideal_temp': '20°C – 30°C',
                'image_url': 'https://plus.unsplash.com/premium_photo-1661962692059-55d5a4319814?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Vigorous maize hybrid cultivated with precision seed spacing and drip fertigation, '
                    'ideal for dual-purpose grain and silage productivity.'
                ),
                'is_featured': True,
            },
            {
                'name': 'Hydroponic Heirloom Greens',
                'crop_type': 'Vegetable',
                'season': 'All-Season',
                'soil_type': 'Peaty',
                'expected_yield': '38 tons/hectare (Controlled)',
                'water_requirement': 'Ultra-Low (Recirculated 90% saved)',
                'ideal_temp': '18°C – 24°C',
                'image_url': 'https://images.unsplash.com/photo-1788122137592-ea63aa184102?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Climate-controlled greenhouse leafy greens grown in automated nutrient film channels '
                    'with real-time pH, EC, and PAR light telemetry.'
                ),
                'is_featured': True,
            },
            {
                'name': 'Organic Chickpea (Desi)',
                'crop_type': 'Pulse',
                'season': 'Rabi',
                'soil_type': 'Black Clay',
                'expected_yield': '2.4 tons/hectare',
                'water_requirement': 'Low (300–400 mm)',
                'ideal_temp': '15°C – 26°C',
                'image_url': 'https://images.unsplash.com/photo-1725972281307-bc3da61c7575?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Nitrogen-fixing legume rotation crop that enriches soil organic carbon and thrives on residual '
                    'monsoon moisture in deep black clay soils.'
                ),
                'is_featured': False,
            },
            {
                'name': 'Drip-Irrigated Organic Spinach & Kale',
                'crop_type': 'Vegetable',
                'season': 'Zaid',
                'soil_type': 'Sandy Loam',
                'expected_yield': '22 tons/hectare',
                'water_requirement': 'Low-Moderate (350–450 mm)',
                'ideal_temp': '16°C – 25°C',
                'image_url': 'https://images.unsplash.com/photo-1788122137592-ea63aa184102?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Fast-maturing nutrient-dense leafy crop cultivated in raised beds with solar-powered drip tape '
                    'and bio-compost mulching.'
                ),
                'is_featured': False,
            },
        ]

        created_crops = []
        for item in crops_data:
            crop, _ = Crop.objects.get_or_create(
                name=item['name'],
                defaults={**item, 'created_by': admin_user},
            )
            created_crops.append(crop)

        tips_data = [
            {
                'title': 'Sensor-Guided Drip Irrigation Scheduling',
                'category': 'Irrigation',
                'priority': 'Essential',
                'impact_metric': 'Saves 38% water & boosts root uptake',
                'image_url': 'https://images.unsplash.com/photo-1692369584496-3216a88f94c1?auto=format&fit=crop&w=1200&q=80',
                'summary': (
                    'Place capacitive soil moisture probes at 15 cm and 30 cm root depths. Trigger drip cycles only '
                    'when available moisture drops below 45% to avoid nutrient leaching.'
                ),
            },
            {
                'title': 'Drone NDVI Multispectral Canopy Scouting',
                'category': 'Precision Tech',
                'priority': 'Advanced',
                'impact_metric': 'Detects crop stress 10 days earlier',
                'image_url': 'https://images.unsplash.com/photo-1713952160156-bb59cac789a9?auto=format&fit=crop&w=1200&q=80',
                'summary': (
                    'Weekly automated drone passes generate Normalized Difference Vegetation Index (NDVI) maps, '
                    'pinpointing localized nitrogen deficiency or pest hotspots before visible leaf yellowing.'
                ),
            },
            {
                'title': 'Legume-Cereal Crop Rotation & Cover Cropping',
                'category': 'Soil Health',
                'priority': 'Essential',
                'impact_metric': '+28% natural soil nitrogen retention',
                'image_url': 'https://images.unsplash.com/photo-1466443679475-4c93a5aa58ed?auto=format&fit=crop&w=1200&q=80',
                'summary': (
                    'Alternate heavy-feeding cereals like wheat and maize with chickpea or clover cover crops '
                    'to restore rhizobial nitrogen fixation and suppress soil-borne weeds.'
                ),
            },
            {
                'title': 'Integrated Pest Management (IPM) with Pheromone Traps',
                'category': 'Pest Control',
                'priority': 'Seasonal',
                'impact_metric': 'Reduces synthetic spray use by 60%',
                'image_url': 'https://images.unsplash.com/photo-1777377371993-734aaec2fe22?auto=format&fit=crop&w=1200&q=80',
                'summary': (
                    'Deploy solar pheromone traps and beneficial ladybird habitats along field perimeters to monitor '
                    'pest thresholds before applying targeted neem-based bio-controls.'
                ),
            },
        ]
        for tip in tips_data:
            FarmingTip.objects.get_or_create(title=tip['title'], defaults=tip)

        today = date.today()
        updates_data = [
            {
                'title': 'Autonomous Micro-Drones Cut Precision Foliar Spraying Drift by 72%',
                'tag': 'Innovation',
                'source': 'AgriTech Robotics Bulletin',
                'published_date': today - timedelta(days=3),
                'image_url': 'https://images.unsplash.com/photo-1713952160156-bb59cac789a9?auto=format&fit=crop&w=1200&q=80',
                'is_urgent': False,
                'summary': (
                    'Field trials across 400 hectares of paddy and maize confirm that terrain-following spray drones '
                    'deliver uniform micro-droplet coverage while cutting chemical inputs dramatically.'
                ),
            },
            {
                'title': 'Rabi Soil Moisture Advisory: Pre-Sowing Mulch Retention Recommended',
                'tag': 'Climate Advisory',
                'source': 'Regional Agro-Met Center',
                'published_date': today - timedelta(days=7),
                'image_url': 'https://images.unsplash.com/photo-1758004071806-4e6c85984f51?auto=format&fit=crop&w=1200&q=80',
                'is_urgent': True,
                'summary': (
                    'Warm daytime anomalies increase topsoil evaporation. Farmers preparing Rabi wheat and chickpea plots '
                    'are advised to retain crop residue mulch and adopt zero-till seed drills.'
                ),
            },
            {
                'title': 'Solar Micro-Irrigation Subsidies Expanded for Smallholder Cooperatives',
                'tag': 'Sustainability',
                'source': 'Green Harvest Policy Digest',
                'published_date': today - timedelta(days=14),
                'image_url': 'https://plus.unsplash.com/premium_photo-1661963815989-35a225dda4e5?auto=format&fit=crop&w=1200&q=80',
                'is_urgent': False,
                'summary': (
                    'New watershed grants cover solar pump controllers and drip manifolds for plots under 5 hectares, '
                    'accelerating zero-emission irrigation transitions.'
                ),
            },
        ]
        for upd in updates_data:
            AgriUpdate.objects.get_or_create(title=upd['title'], defaults=upd)

        farmers_data = [
            {
                'farmer_name': 'Meera Deshmukh',
                'email': 'meera.deshmukh@greenvalley.org',
                'phone': '+91 98234 56120',
                'location': 'Nashik, Maharashtra',
                'crop_type': 'Vegetables & Horticulture',
                'land_area': Decimal('6.50'),
            },
            {
                'farmer_name': 'Harpreet Singh Gill',
                'email': 'harpreet.gill@punjabfarms.in',
                'phone': '+91 98761 44210',
                'location': 'Ludhiana, Punjab',
                'crop_type': 'Wheat',
                'land_area': Decimal('14.20'),
            },
            {
                'farmer_name': 'Elena Rodriguez',
                'email': 'elena@sunridgeorganics.com',
                'phone': '+1 559 412 8834',
                'location': 'Fresno, California',
                'crop_type': 'Maize / Corn',
                'land_area': Decimal('28.00'),
            },
        ]
        for f in farmers_data:
            FarmerRegistration.objects.get_or_create(email=f['email'], defaults=f)

        plots_data = [
            {
                'plot_name': 'Emerald Terrace Plot A1',
                'location': 'North Watershed Ridge',
                'area_hectares': Decimal('12.5'),
                'crop': created_crops[0],
                'irrigation_method': 'Drip Irrigation',
                'soil_moisture_pct': 64,
                'status': 'Optimal',
                'owner': demo_user,
            },
            {
                'plot_name': 'Suncrest Wheat Sector 3',
                'location': 'Alluvial East Basin',
                'area_hectares': Decimal('18.0'),
                'crop': created_crops[1],
                'irrigation_method': 'Sprinkler',
                'soil_moisture_pct': 41,
                'status': 'Needs Water',
                'owner': demo_user,
            },
            {
                'plot_name': 'Smart Glasshouse Bay 2',
                'location': 'AgriTech Innovation Campus',
                'area_hectares': Decimal('2.4'),
                'crop': created_crops[3],
                'irrigation_method': 'Subsurface Drip',
                'soil_moisture_pct': 72,
                'status': 'Harvesting Soon',
                'owner': admin_user,
            },
        ]
        for p in plots_data:
            FieldPlot.objects.get_or_create(plot_name=p['plot_name'], defaults=p)

        self.stdout.write(self.style.SUCCESS('AgriTech Learning Hub seed data verified & populated successfully!'))
