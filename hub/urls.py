from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),
    path('solutions/', views.solutions_hub, name='solutions_hub'),
    path('resources/', views.resources_hub, name='resources_hub'),
    path('contact/', views.contact_view, name='contact'),
    path('experiments/', views.experiments_index, name='experiments_index'),

    # Experiment 1: Pure HTML5 & CSS3 Agricultural Showcase
    path('experiments/1-html-css/', views.exp1_html_css, name='exp1_html_css'),

    # Experiment 2: JavaScript Form Validation (Farmer Registration)
    path('experiments/2-js-validation/', views.exp2_js_validation, name='exp2_js_validation'),
    path('experiments/2-js-validation/api/register/', views.exp2_register_api, name='exp2_register_api'),

    # Experiment 3: Django Project & Site Administration
    path('experiments/3-django-admin/', views.exp3_django_admin, name='exp3_django_admin'),

    # Experiment 4: Dynamic Django Templates & 12 Types of Indian Agriculture
    path('experiments/4-django-templates/', views.exp4_django_templates, name='exp4_django_templates'),
    path('knowledge/', views.exp4_django_templates, name='agriculture_knowledge'),
    path('crops/<slug:slug>/', views.crop_detail, name='crop_detail'),

    # Experiment 5 & 10: CRUD Operations Using Django ORM
    path('experiments/5-crud-crops/', views.exp5_crop_list, name='exp5_crop_list'),
    path('experiments/5-crud-crops/create/', views.exp5_crop_create, name='exp5_crop_create'),
    path('experiments/5-crud-crops/<int:pk>/edit/', views.exp5_crop_update, name='exp5_crop_update'),
    path('experiments/5-crud-crops/<int:pk>/delete/', views.exp5_crop_delete, name='exp5_crop_delete'),

    # Experiment 6: User Authentication & Protected Workspace
    path('experiments/6-auth/', views.exp6_auth, name='exp6_auth'),
    path('accounts/signup/', views.signup_view, name='signup'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),

    # Experiment 7: User Profile Image Management & Validation
    path('profile/', views.profile_view, name='profile'),
    path('profile/remove-avatar/', views.profile_remove_avatar, name='profile_remove_avatar'),
    path('experiments/7-profile-images/', views.profile_view, name='exp7_profile'),

    # Experiment 8: Django Pagination (Agricultural Records Explorer)
    path('records/', views.records_explorer, name='records_explorer'),
    path('experiments/8-pagination/', views.records_explorer, name='exp8_pagination'),

    # Experiment 9 & 10: Production Deployment & Platform Architecture
    path('platform-architecture/', views.deployment_overview, name='deployment_overview'),
    path('experiments/9-deployment/', views.deployment_overview, name='exp9_deployment'),
]
