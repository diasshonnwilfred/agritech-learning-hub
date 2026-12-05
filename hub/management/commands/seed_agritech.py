from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from hub.models import AgriUpdate, Crop, FarmerRegistration, FarmingTip, FieldPlot, UserProfile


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

        UserProfile.objects.get_or_create(
            user=admin_user,
            defaults={
                'location': 'Bengaluru, Karnataka',
                'specialty': 'Platform Agronomy & Smart Telemetry',
                'bio': 'Lead agricultural systems administrator managing crop catalogs and field datasets.',
            },
        )
        UserProfile.objects.get_or_create(
            user=demo_user,
            defaults={
                'location': 'Anand, Gujarat',
                'specialty': 'Drip Irrigation & Crop Rotation',
                'bio': 'Progressive farmer testing soil moisture sensors and legume-cereal crop rotations.',
            },
        )

        crops_data = [
            {
                'name': 'Basmati Rice (Pusa 1121)',
                'crop_type': 'Cereal',
                'season': 'Kharif',
                'soil_type': 'Alluvial',
                'expected_yield': '4.8 tons/hectare',
                'water_requirement': 'High (1,100–1,400 mm)',
                'ideal_temp': '22°C – 32°C',
                'image_url': 'https://images.unsplash.com/photo-1646928998297-5fb2a10aca27?auto=format&fit=crop&w=1400&q=80',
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
                'image_url': 'https://images.unsplash.com/photo-1786195919769-1fb550ecf9c5?auto=format&fit=crop&w=1400&q=80',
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
                'image_url': 'https://images.unsplash.com/photo-1583746033310-eff96ab31a39?auto=format&fit=crop&w=1400&q=80',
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
                'image_url': 'https://images.unsplash.com/photo-1777144408333-f0b2ab20af35?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Fast-maturing nutrient-dense leafy crop cultivated in raised beds with solar-powered drip tape '
                    'and bio-compost mulching.'
                ),
                'is_featured': False,
            },
            {
                'name': 'Pearl Millet (Bajra HHB-67)',
                'crop_type': 'Cereal',
                'season': 'Kharif',
                'soil_type': 'Sandy Loam',
                'expected_yield': '2.9 tons/hectare',
                'water_requirement': 'Low (250–400 mm)',
                'ideal_temp': '26°C – 36°C',
                'image_url': 'https://images.unsplash.com/photo-1632666243899-817d6d7dfb0f?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Climate-resilient dryland millet cultivated across semi-arid belts of Rajasthan and Gujarat '
                    'with minimal irrigation and high iron-zinc nutritional density.'
                ),
                'is_featured': False,
            },
            {
                'name': 'Rabi Sorghum (Jowar Maldandi)',
                'crop_type': 'Cereal',
                'season': 'Rabi',
                'soil_type': 'Black Clay',
                'expected_yield': '2.5 tons/hectare',
                'water_requirement': 'Low (320–450 mm)',
                'ideal_temp': '20°C – 30°C',
                'image_url': 'https://images.unsplash.com/photo-1757518417812-e6af270bdd07?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Drought-hardy post-monsoon grain and fodder crop thriving on residual moisture in Deccan '
                    'black soils with contour bund moisture conservation.'
                ),
                'is_featured': False,
            },
            {
                'name': 'Highland Tea (Assam & Munnar)',
                'crop_type': 'Cash Crop',
                'season': 'Perennial',
                'soil_type': 'Laterite',
                'expected_yield': '2.2 tons/hectare (Made Tea)',
                'water_requirement': 'High (1,500–2,500 mm)',
                'ideal_temp': '18°C – 28°C',
                'image_url': 'https://images.unsplash.com/photo-1785326505413-95f833e95b33?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Perennial plantation crop flourishing on well-drained acidic hill slopes with shade-tree '
                    'agroforestry and selective two-leaf-and-a-bud plucking.'
                ),
                'is_featured': False,
            },
            {
                'name': 'Yellow Mustard (Pusa Mustard-30)',
                'crop_type': 'Oilseed',
                'season': 'Rabi',
                'soil_type': 'Sandy Loam',
                'expected_yield': '2.1 tons/hectare',
                'water_requirement': 'Low-Moderate (300–400 mm)',
                'ideal_temp': '12°C – 25°C',
                'image_url': 'https://images.unsplash.com/photo-1779212508125-a00136b5eb28?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Low-erucic winter oilseed well suited for extensive cultivation and honeybee pollination synergy '
                    'across northern Indian plains.'
                ),
                'is_featured': False,
            },
            {
                'name': 'Summer Green Gram (Moong)',
                'crop_type': 'Pulse',
                'season': 'Zaid',
                'soil_type': 'Alluvial',
                'expected_yield': '1.4 tons/hectare',
                'water_requirement': 'Low (250–350 mm)',
                'ideal_temp': '25°C – 35°C',
                'image_url': 'https://images.unsplash.com/photo-1758158286655-f0d93d86e174?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'Short-duration 65-day catch crop grown between wheat harvest and rice transplanting to boost '
                    'farmer income and restore soil organic nitrogen.'
                ),
                'is_featured': False,
            },
            {
                'name': 'Terrace Ginger & Cardamom',
                'crop_type': 'Spice',
                'season': 'Kharif',
                'soil_type': 'Red Loam',
                'expected_yield': '16 tons/hectare (Fresh Rhizome)',
                'water_requirement': 'Moderate-High (1,200 mm)',
                'ideal_temp': '18°C – 27°C',
                'image_url': 'https://images.unsplash.com/photo-1677148472698-52ddfc20a8a6?auto=format&fit=crop&w=1400&q=80',
                'description': (
                    'High-value organic spice cultivated on mulched Himalayan and Meghalaya terraces with natural '
                    'leaf-litter compost and hillside drainage.'
                ),
                'is_featured': False,
            },
        ]

        created_crops = []
        for item in crops_data:
            crop, created = Crop.objects.get_or_create(
                name=item['name'],
                defaults={**item, 'created_by': admin_user},
            )
            if not created and crop.image_url != item['image_url']:
                crop.image_url = item['image_url']
                crop.save(update_fields=['image_url'])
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
                'image_url': 'https://images.unsplash.com/photo-1545309451-fc04a9c4bc5b?auto=format&fit=crop&w=1200&q=80',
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
                'image_url': 'https://images.unsplash.com/photo-1500320821405-8fc1732209ca?auto=format&fit=crop&w=1200&q=80',
                'summary': (
                    'Deploy solar pheromone traps and beneficial ladybird habitats along field perimeters to monitor '
                    'pest thresholds before applying targeted neem-based bio-controls.'
                ),
            },
            {
                'title': 'Biochar & Vermicompost Soil Carbon Enrichment',
                'category': 'Organic Farming',
                'priority': 'Essential',
                'impact_metric': 'Improves water holding by 22%',
                'image_url': 'https://images.unsplash.com/photo-1786206771329-63200fe8c7d7?auto=format&fit=crop&w=1200&q=80',
                'summary': (
                    'Blend farmyard vermicompost with agricultural residue biochar prior to sowing to boost '
                    'cation exchange capacity and nourish beneficial rhizosphere microbes.'
                ),
            },
            {
                'title': 'Contour Bunding for Dryland Rainwater Harvesting',
                'category': 'Irrigation',
                'priority': 'Seasonal',
                'impact_metric': 'Captures 45% more monsoon runoff',
                'image_url': 'https://images.unsplash.com/photo-1765052293572-433f50e3d020?auto=format&fit=crop&w=1200&q=80',
                'summary': (
                    'Construct vegetated earthen contour bunds along gentle slopes in semi-arid regions to slow '
                    'runoff and recharge root-zone moisture for millets and pulses.'
                ),
            },
            {
                'title': 'Hermetic Grain Storage Against Post-Harvest Loss',
                'category': 'Harvest & Storage',
                'priority': 'Essential',
                'impact_metric': 'Cuts weevil & mold loss below 1%',
                'image_url': 'https://images.unsplash.com/photo-1791551973389-44f83bd0c8af?auto=format&fit=crop&w=1200&q=80',
                'summary': (
                    'Dry harvested cereal and pulse grains below 12% moisture and seal in triple-layer hermetic '
                    'bags to eliminate oxygen-dependent storage pests without chemical fumigants.'
                ),
            },
        ]
        for tip in tips_data:
            tip_obj, created = FarmingTip.objects.get_or_create(title=tip['title'], defaults=tip)
            if not created and tip_obj.image_url != tip['image_url']:
                tip_obj.image_url = tip['image_url']
                tip_obj.save(update_fields=['image_url'])

        today = date.today()
        updates_data = [
            {
                'title': 'Autonomous Micro-Drones Cut Precision Foliar Spraying Drift by 72%',
                'tag': 'Innovation',
                'source': 'AgriTech Robotics Bulletin',
                'published_date': today - timedelta(days=3),
                'image_url': 'https://images.unsplash.com/photo-1524486361537-8ad15938e1a3?auto=format&fit=crop&w=1200&q=80',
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
                'image_url': 'https://images.unsplash.com/photo-1787755930031-d360b0855bd4?auto=format&fit=crop&w=1200&q=80',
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
                'image_url': 'https://images.unsplash.com/photo-1504279577054-acfeccf8fc52?auto=format&fit=crop&w=1200&q=80',
                'is_urgent': False,
                'summary': (
                    'New watershed grants cover solar pump controllers and drip manifolds for plots under 5 hectares, '
                    'accelerating zero-emission irrigation transitions.'
                ),
            },
        ]
        for upd in updates_data:
            upd_obj, created = AgriUpdate.objects.get_or_create(title=upd['title'], defaults=upd)
            if not created and upd_obj.image_url != upd['image_url']:
                upd_obj.image_url = upd['image_url']
                upd_obj.save(update_fields=['image_url'])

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
            {
                'farmer_name': 'Lakshmi Narayanan',
                'email': 'lakshmi.n@kaveridelta.org',
                'phone': '+91 94432 88109',
                'location': 'Thanjavur, Tamil Nadu',
                'crop_type': 'Rice',
                'land_area': Decimal('4.75'),
            },
            {
                'farmer_name': 'Bikramjit Bora',
                'email': 'bikram.bora@assamtea.in',
                'phone': '+91 98640 22319',
                'location': 'Jorhat, Assam',
                'crop_type': 'Orchard & Fruit',
                'land_area': Decimal('11.50'),
            },
            {
                'farmer_name': 'Suman Rathore',
                'email': 'suman.rathore@drylandcoop.in',
                'phone': '+91 97821 33405',
                'location': 'Jodhpur, Rajasthan',
                'crop_type': 'Pulses & Legumes',
                'land_area': Decimal('9.80'),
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
