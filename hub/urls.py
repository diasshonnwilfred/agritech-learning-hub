from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),
    path('experiments/', views.experiments_index, name='experiments_index'),

    # Experiment 1: Pure HTML5 & CSS3
    path('experiments/1-html-css/', views.exp1_html_css, name='exp1_html_css'),

    # Experiment 2: JavaScript Form Validation
    path('experiments/2-js-validation/', views.exp2_js_validation, name='exp2_js_validation'),
    path('experiments/2-js-validation/api/register/', views.exp2_register_api, name='exp2_register_api'),

    # Experiment 3: Django Project & Admin
    path('experiments/3-django-admin/', views.exp3_django_admin, name='exp3_django_admin'),

    # Experiment 4: Dynamic Django Templates & Crops
    path('experiments/4-django-templates/', views.exp4_django_templates, name='exp4_django_templates'),
    path('crops/<slug:slug>/', views.crop_detail, name='crop_detail'),

    # Experiment 5: CRUD Operations with Django ORM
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
]

