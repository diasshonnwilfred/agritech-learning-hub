import json
import re
from decimal import Decimal, InvalidOperation

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.db.models import Q, Sum
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .experiments_data import EXPERIMENTS
from .forms import (
    ContactForm,
    CropForm,
    FarmerLoginForm,
    FarmerSignupForm,
    FieldPlotForm,
    UserProfileForm,
)
from .indian_agriculture_data import INDIAN_AGRICULTURE_TYPES
from .models import (
    AgriUpdate,
    ContactMessage,
    Crop,
    FarmerRegistration,
    FarmingTip,
    FieldPlot,
    UserProfile,
)


def home(request):
    featured_crops = Crop.objects.filter(is_featured=True)[:4]
    if not featured_crops.exists():
        featured_crops = Crop.objects.all()[:4]
    latest_tips = FarmingTip.objects.filter(is_active=True)[:3]
    latest_updates = AgriUpdate.objects.all()[:3]
    total_hectares = FieldPlot.objects.aggregate(total=Sum('area_hectares'))['total'] or Decimal('245.5')

    context = {
        'experiments': EXPERIMENTS,
        'featured_crops': featured_crops,
        'latest_tips': latest_tips,
        'latest_updates': latest_updates,
        'stats': {
            'crops_count': Crop.objects.count(),
            'farmers_count': FarmerRegistration.objects.count(),
            'tips_count': FarmingTip.objects.filter(is_active=True).count(),
            'hectares_monitored': int(total_hectares) + 1200,
        },
    }
    return render(request, 'hub/home.html', context)


def about(request):
    return render(request, 'hub/about.html', {
        'experiments': EXPERIMENTS,
        'crops_count': Crop.objects.count(),
        'plots_count': FieldPlot.objects.count(),
    })


def search(request):
    query = request.GET.get('q', '').strip()
    crops = Crop.objects.none()
    tips = FarmingTip.objects.none()
    updates = AgriUpdate.objects.none()
    matching_experiments = []

    if query:
        crops = Crop.objects.filter(
            Q(name__icontains=query)
            | Q(crop_type__icontains=query)
            | Q(season__icontains=query)
            | Q(soil_type__icontains=query)
            | Q(description__icontains=query)
        )
        tips = FarmingTip.objects.filter(
            Q(title__icontains=query) | Q(category__icontains=query) | Q(summary__icontains=query)
        )
        updates = AgriUpdate.objects.filter(
            Q(title__icontains=query) | Q(tag__icontains=query) | Q(summary__icontains=query)
        )
        q_lower = query.lower()
        matching_experiments = [
            exp for exp in EXPERIMENTS
            if q_lower in exp['title'].lower()
            or q_lower in exp['description'].lower()
            or any(q_lower in tag.lower() for tag in exp['tags'])
        ]

    total_results = crops.count() + tips.count() + updates.count() + len(matching_experiments)
    return render(request, 'hub/search.html', {
        'query': query,
        'crops': crops,
        'tips': tips,
        'updates': updates,
        'matching_experiments': matching_experiments,
        'total_results': total_results,
    })


def experiments_index(request):
    return render(request, 'hub/experiments_index.html', {'experiments': EXPERIMENTS})


# --- EXPERIMENT 1: Pure HTML5 & CSS3 Agriculture Webpage ---
def exp1_html_css(request):
    return render(request, 'hub/exp1_html_css.html')


# --- EXPERIMENT 2: JavaScript Form Validation ---
def exp2_js_validation(request):
    recent_farmers = FarmerRegistration.objects.all()[:6]
    return render(request, 'hub/exp2_js_validation.html', {
        'recent_farmers': recent_farmers,
        'total_registered': FarmerRegistration.objects.count(),
    })


@require_POST
def exp2_register_api(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'success': False, 'errors': {'__all__': 'Invalid JSON request payload.'}}, status=400)

    farmer_name = (payload.get('farmer_name') or '').strip()
    email = (payload.get('email') or '').strip()
    phone = (payload.get('phone') or '').strip()
    location = (payload.get('location') or '').strip()
    crop_type = (payload.get('crop_type') or '').strip()
    land_area_raw = str(payload.get('land_area') or '').strip()

    errors = {}
    if len(farmer_name) < 3:
        errors['farmer_name'] = 'Farmer name must be at least 3 characters.'
    if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]{2,}$', email):
        errors['email'] = 'Please enter a valid email address.'
    digits_only = re.sub(r'\D', '', phone)
    if len(digits_only) < 10 or len(digits_only) > 15:
        errors['phone'] = 'Phone number must contain between 10 and 15 digits.'
    if len(location) < 2:
        errors['location'] = 'Location is required.'
    if not crop_type:
        errors['crop_type'] = 'Please select a primary crop type.'
    try:
        land_area = Decimal(land_area_raw)
        if land_area <= 0 or land_area > Decimal('100000'):
            errors['land_area'] = 'Land area must be greater than 0 and realistic.'
    except (InvalidOperation, ValueError):
        errors['land_area'] = 'Land area must be a valid number.'
        land_area = None

    if errors:
        return JsonResponse({'success': False, 'errors': errors}, status=400)

    record = FarmerRegistration.objects.create(
        farmer_name=farmer_name,
        email=email,
        phone=phone,
        location=location,
        crop_type=crop_type,
        land_area=land_area,
    )
    return JsonResponse({
        'success': True,
        'message': f'Farmer "{record.farmer_name}" successfully registered and stored in SQLite!',
        'record': {
            'id': record.id,
            'farmer_name': record.farmer_name,
            'email': record.email,
            'phone': record.phone,
            'location': record.location,
            'crop_type': record.crop_type,
            'land_area': str(record.land_area),
            'registered_at': record.registered_at.strftime('%b %d, %Y %H:%M'),
        },
        'total_registered': FarmerRegistration.objects.count(),
    })


# --- EXPERIMENT 3: Simple Django Project & Admin ---
def exp3_django_admin(request):
    model_stats = [
        {
            'name': 'Crop',
            'count': Crop.objects.count(),
            'description': 'Cultivation catalog with season, soil, yield, and agronomic notes.',
            'admin_url': '/admin/hub/crop/',
            'icon': 'bi-flower1',
        },
        {
            'name': 'FarmingTip',
            'count': FarmingTip.objects.count(),
            'description': 'Actionable precision farming, irrigation, and soil health advisories.',
            'admin_url': '/admin/hub/farmingtip/',
            'icon': 'bi-lightbulb',
        },
        {
            'name': 'AgriUpdate',
            'count': AgriUpdate.objects.count(),
            'description': 'Seasonal updates, climate alerts, and agricultural research briefs.',
            'admin_url': '/admin/hub/agriupdate/',
            'icon': 'bi-newspaper',
        },
        {
            'name': 'FarmerRegistration',
            'count': FarmerRegistration.objects.count(),
            'description': 'Farmer records captured and validated via Experiment 2.',
            'admin_url': '/admin/hub/farmerregistration/',
            'icon': 'bi-people',
        },
        {
            'name': 'FieldPlot',
            'count': FieldPlot.objects.count(),
            'description': 'Monitored agricultural land plots, moisture %, and irrigation type.',
            'admin_url': '/admin/hub/fieldplot/',
            'icon': 'bi-geo-alt',
        },
        {
            'name': 'Auth User',
            'count': User.objects.count(),
            'description': 'Django built-in user accounts & staff permissions.',
            'admin_url': '/admin/auth/user/',
            'icon': 'bi-person-badge',
        },
    ]
    return render(request, 'hub/exp3_django_admin.html', {
        'model_stats': model_stats,
        'sample_crops': Crop.objects.all()[:4],
        'sample_plots': FieldPlot.objects.select_related('crop').all()[:4],
    })


# --- EXPERIMENT 4: Django Templates to Display Dynamic Content ---
def exp4_django_templates(request):
    selected_season = request.GET.get('season', '').strip()
    selected_type = request.GET.get('type', '').strip()
    selected_category = request.GET.get('category', '').strip()

    crops = Crop.objects.all()
    if selected_season:
        crops = crops.filter(season=selected_season)
    if selected_type:
        crops = crops.filter(crop_type=selected_type)

    tips = FarmingTip.objects.filter(is_active=True)
    if selected_category:
        tips = tips.filter(category=selected_category)

    updates = AgriUpdate.objects.all()

    return render(request, 'hub/exp4_django_templates.html', {
        'crops': crops,
        'tips': tips,
        'updates': updates,
        'indian_agriculture_types': INDIAN_AGRICULTURE_TYPES,
        'seasons': [choice[0] for choice in Crop.SEASON_CHOICES],
        'crop_types': [choice[0] for choice in Crop.CROP_TYPE_CHOICES],
        'tip_categories': [choice[0] for choice in FarmingTip.CATEGORY_CHOICES],
        'selected_season': selected_season,
        'selected_type': selected_type,
        'selected_category': selected_category,
    })


def crop_detail(request, slug):
    crop = get_object_or_404(Crop, slug=slug)
    related_crops = Crop.objects.filter(season=crop.season).exclude(pk=crop.pk)[:3]
    related_tips = FarmingTip.objects.filter(is_active=True)[:3]
    return render(request, 'hub/crop_detail.html', {
        'crop': crop,
        'related_crops': related_crops,
        'related_tips': related_tips,
    })


# --- EXPERIMENT 5: CRUD Operations Using Django ORM ---
def exp5_crop_list(request):
    query = request.GET.get('q', '').strip()
    crop_type = request.GET.get('crop_type', '').strip()
    season = request.GET.get('season', '').strip()

    crops = Crop.objects.all()
    if query:
        crops = crops.filter(
            Q(name__icontains=query)
            | Q(soil_type__icontains=query)
            | Q(description__icontains=query)
            | Q(expected_yield__icontains=query)
        )
    if crop_type:
        crops = crops.filter(crop_type=crop_type)
    if season:
        crops = crops.filter(season=season)

    return render(request, 'hub/exp5_crop_list.html', {
        'crops': crops,
        'total_crops': Crop.objects.count(),
        'featured_count': Crop.objects.filter(is_featured=True).count(),
        'query': query,
        'selected_type': crop_type,
        'selected_season': season,
        'crop_types': [c[0] for c in Crop.CROP_TYPE_CHOICES],
        'seasons': [s[0] for s in Crop.SEASON_CHOICES],
    })


def exp5_crop_create(request):
    if request.method == 'POST':
        form = CropForm(request.POST)
        if form.is_valid():
            crop = form.save(commit=False)
            if request.user.is_authenticated:
                crop.created_by = request.user
            crop.save()
            messages.success(request, f'Crop "{crop.name}" was created and saved to SQLite!')
            return redirect('exp5_crop_list')
        messages.error(request, 'Please correct the errors below before saving the crop record.')
    else:
        form = CropForm()

    return render(request, 'hub/exp5_crop_form.html', {
        'form': form,
        'mode': 'Create',
        'page_title': 'Add New Crop Record',
    })


def exp5_crop_update(request, pk):
    crop = get_object_or_404(Crop, pk=pk)
    if request.method == 'POST':
        form = CropForm(request.POST, instance=crop)
        if form.is_valid():
            updated_crop = form.save()
            messages.success(request, f'Crop "{updated_crop.name}" was updated successfully!')
            return redirect('exp5_crop_list')
        messages.error(request, 'Could not update crop record. Please fix the highlighted fields.')
    else:
        form = CropForm(instance=crop)

    return render(request, 'hub/exp5_crop_form.html', {
        'form': form,
        'crop': crop,
        'mode': 'Update',
        'page_title': f'Edit Crop: {crop.name}',
    })


def exp5_crop_delete(request, pk):
    crop = get_object_or_404(Crop, pk=pk)
    if request.method == 'POST':
        crop_name = crop.name
        crop.delete()
        messages.success(request, f'Crop "{crop_name}" was permanently deleted from the database.')
        return redirect('exp5_crop_list')

    return render(request, 'hub/exp5_crop_confirm_delete.html', {'crop': crop})


# --- EXPERIMENT 6: User Authentication System ---
def exp6_auth(request):
    return render(request, 'hub/exp6_auth.html', {
        'users_count': User.objects.count(),
        'session_key_preview': (request.session.session_key[:10] + '...') if request.session.session_key else 'Not initialized yet',
    })


def signup_view(request):
    if request.user.is_authenticated:
        messages.info(request, f'You are already signed in as {request.user.username}.')
        return redirect('dashboard')

    if request.method == 'POST':
        form = FarmerSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to AgriTech Learning Hub, {user.first_name or user.username}! Your account is active.')
            return redirect('dashboard')
        messages.error(request, 'Registration failed. Please check the password requirements and form errors below.')
    else:
        form = FarmerSignupForm()

    return render(request, 'registration/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        messages.info(request, f'You are already logged in as {request.user.username}.')
        return redirect('dashboard')

    next_url = request.GET.get('next') or request.POST.get('next') or ''
    if request.method == 'POST':
        form = FarmerLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}! Session started.')
            if next_url and next_url.startswith('/'):
                return redirect(next_url)
            return redirect('dashboard')
        messages.error(request, 'Invalid username or password. Please verify your credentials and try again.')
    else:
        form = FarmerLoginForm()

    return render(request, 'registration/login.html', {'form': form, 'next': next_url})


def logout_view(request):
    if request.method == 'POST':
        username = request.user.username if request.user.is_authenticated else ''
        logout(request)
        if username:
            messages.success(request, f'You have been securely logged out ({username}). See you in the fields!')
        return redirect('home')
    # Friendly fallback if visited via GET link
    if request.user.is_authenticated:
        username = request.user.username
        logout(request)
        messages.success(request, f'You have been logged out ({username}).')
    return redirect('home')


@login_required
def dashboard_view(request):
    if request.method == 'POST':
        action = request.POST.get('action', '')
        if action == 'add_plot':
            plot_form = FieldPlotForm(request.POST)
            if plot_form.is_valid():
                plot = plot_form.save(commit=False)
                plot.owner = request.user
                plot.save()
                messages.success(request, f'Field plot "{plot.plot_name}" added to your protected workspace!')
                return redirect('dashboard')
            messages.error(request, 'Could not add field plot. Please check the values entered.')
        elif action == 'delete_plot':
            plot_id = request.POST.get('plot_id')
            plot = get_object_or_404(FieldPlot, pk=plot_id)
            if plot.owner == request.user or request.user.is_staff:
                name = plot.plot_name
                plot.delete()
                messages.success(request, f'Field plot "{name}" removed from your workspace.')
            else:
                messages.error(request, 'You can only remove plots that belong to your account.')
            return redirect('dashboard')
    else:
        plot_form = FieldPlotForm()

    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    user_plots = FieldPlot.objects.select_related('crop').filter(Q(owner=request.user) | Q(owner__isnull=True))
    return render(request, 'hub/dashboard.html', {
        'profile': profile,
        'plot_form': plot_form,
        'user_plots': user_plots,
        'crops_count': Crop.objects.count(),
        'tips': FarmingTip.objects.filter(is_active=True)[:2],
        'session_expiry': request.session.get_expiry_age(),
    })


# --- LAB 7: User Profile Image Management & Validation ---
@login_required
def profile_view(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    old_avatar_name = profile.avatar.name if profile.avatar else None

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            uploaded_new_avatar = bool(request.FILES.get('avatar'))
            cleared_avatar = form.cleaned_data.get('avatar') is False
            if (uploaded_new_avatar or cleared_avatar) and old_avatar_name:
                storage = profile.avatar.storage
                if storage.exists(old_avatar_name):
                    storage.delete(old_avatar_name)
            updated_profile = form.save(commit=False)
            if cleared_avatar:
                updated_profile.avatar = None
            updated_profile.save()
            if uploaded_new_avatar:
                messages.success(request, 'Your profile photo and details were validated and updated!')
            elif cleared_avatar:
                messages.info(request, 'Your custom profile photo was removed; default avatar restored.')
            else:
                messages.success(request, 'Profile details saved successfully.')
            return redirect('profile')
        messages.error(request, 'Could not update profile. Please check the image format, size, and field requirements.')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'hub/profile.html', {
        'profile': profile,
        'form': form,
    })


@login_required
@require_POST
def profile_remove_avatar(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if profile.avatar:
        profile.delete_avatar_file()
        profile.save()
        messages.success(request, 'Profile image removed. Restored default botanical avatar.')
    else:
        messages.info(request, 'You are already using the default profile image.')
    return redirect('profile')


# --- LAB 8: Agricultural Records Explorer (Django Paginator) ---
def records_explorer(request):
    dataset = request.GET.get('dataset', 'crops').strip().lower()
    if dataset not in {'crops', 'tips', 'farmers'}:
        dataset = 'crops'

    query = request.GET.get('q', '').strip()
    season_filter = request.GET.get('season', '').strip()
    category_filter = request.GET.get('category', '').strip()

    allowed_per_page = [4, 6, 9, 12]
    try:
        per_page = int(request.GET.get('per_page', 6))
        if per_page not in allowed_per_page:
            per_page = 6
    except (TypeError, ValueError):
        per_page = 6

    if dataset == 'tips':
        qs = FarmingTip.objects.filter(is_active=True)
        if query:
            qs = qs.filter(Q(title__icontains=query) | Q(summary__icontains=query) | Q(category__icontains=query))
        if category_filter:
            qs = qs.filter(category=category_filter)
    elif dataset == 'farmers':
        qs = FarmerRegistration.objects.all()
        if query:
            qs = qs.filter(
                Q(farmer_name__icontains=query)
                | Q(location__icontains=query)
                | Q(crop_type__icontains=query)
            )
    else:
        qs = Crop.objects.all()
        if query:
            qs = qs.filter(
                Q(name__icontains=query)
                | Q(crop_type__icontains=query)
                | Q(soil_type__icontains=query)
                | Q(description__icontains=query)
            )
        if season_filter:
            qs = qs.filter(season=season_filter)

    paginator = Paginator(qs, per_page)
    raw_page = request.GET.get('page', 1)
    page_notice = None

    try:
        page_obj = paginator.page(raw_page)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
        if raw_page not in (None, ''):
            page_notice = f'Invalid page value "{raw_page}" was handled safely — showing Page 1.'
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)
        page_notice = f'Requested page "{raw_page}" is out of range — showing the last available page ({paginator.num_pages}).'

    # Preserve query parameters for pagination links
    preserved_params = request.GET.copy()
    preserved_params.pop('page', None)
    base_query_string = preserved_params.urlencode()

    return render(request, 'hub/records_explorer.html', {
        'dataset': dataset,
        'page_obj': page_obj,
        'paginator': paginator,
        'page_range': paginator.get_elided_page_range(number=page_obj.number, on_each_side=1, on_ends=1),
        'per_page': per_page,
        'allowed_per_page': allowed_per_page,
        'query': query,
        'season_filter': season_filter,
        'category_filter': category_filter,
        'seasons': [c[0] for c in Crop.SEASON_CHOICES],
        'tip_categories': [c[0] for c in FarmingTip.CATEGORY_CHOICES],
        'total_count': paginator.count,
        'page_notice': page_notice,
        'base_query_string': base_query_string,
        'dataset_counts': {
            'crops': Crop.objects.count(),
            'tips': FarmingTip.objects.filter(is_active=True).count(),
            'farmers': FarmerRegistration.objects.count(),
        },
    })


# --- LAB 9 & 10: Platform Architecture, Deployment, Solutions, Resources, Contact ---
def deployment_overview(request):
    static_backend = settings.STORAGES.get('staticfiles', {}).get('BACKEND', 'django.contrib.staticfiles.storage.StaticFilesStorage')
    return render(request, 'hub/deployment_overview.html', {
        'debug_mode': settings.DEBUG,
        'allowed_hosts': settings.ALLOWED_HOSTS,
        'static_backend': static_backend,
        'db_engine': settings.DATABASES['default']['ENGINE'].split('.')[-1],
        'media_url': settings.MEDIA_URL,
        'experiments': EXPERIMENTS,
    })


def solutions_hub(request):
    return render(request, 'hub/solutions_hub.html', {
        'experiments': EXPERIMENTS,
        'crops_count': Crop.objects.count(),
        'farmers_count': FarmerRegistration.objects.count(),
        'plots_count': FieldPlot.objects.count(),
    })


def resources_hub(request):
    return render(request, 'hub/resources_hub.html', {
        'experiments': EXPERIMENTS,
        'indian_count': len(INDIAN_AGRICULTURE_TYPES),
        'crops_count': Crop.objects.count(),
        'tips_count': FarmingTip.objects.filter(is_active=True).count(),
    })


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            msg = form.save()
            messages.success(request, f'Thank you, {msg.name}! Your agronomy inquiry has been received.')
            return redirect('contact')
        messages.error(request, 'Please complete all required contact fields accurately.')
    else:
        form = ContactForm()

    return render(request, 'hub/contact.html', {
        'form': form,
        'recent_messages_count': ContactMessage.objects.count(),
    })
