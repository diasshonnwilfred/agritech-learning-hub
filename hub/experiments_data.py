EXPERIMENTS = [
    {
        'number': '01',
        'short_title': 'Digital Field Showcase',
        'title': 'HTML5 & CSS3 Agricultural Showcase',
        'subtitle': 'Semantic Web Foundations Without Frameworks',
        'description': (
            'A hand-crafted, framework-free agriculture webpage demonstrating semantic HTML5, '
            'responsive CSS Grid & Flexbox layouts, hero imagery, photo gallery, and info cards.'
        ),
        'image': 'https://images.unsplash.com/photo-1483871788521-4f224a86e166?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'exp1_html_css',
        'tags': ['HTML5', 'CSS3', 'Flexbox & Grid'],
        'icon': 'bi-filetype-html',
    },
    {
        'number': '02',
        'short_title': 'Farmer Registration',
        'title': 'Interactive Farmer Registration & JS Validation',
        'subtitle': 'Real-Time Client-Side Validation & Persistence',
        'description': (
            'Interactive Farmer Registration Form with custom JavaScript validation for required fields, '
            'email syntax, phone digits, location, crop selection, and positive land area.'
        ),
        'image': 'https://images.unsplash.com/photo-1777377371993-734aaec2fe22?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'exp2_js_validation',
        'tags': ['JavaScript ES6', 'DOM API', 'Form Validation'],
        'icon': 'bi-ui-checks-grid',
    },
    {
        'number': '03',
        'short_title': 'Site Administration',
        'title': 'Django Architecture & Site Administration',
        'subtitle': 'Models, Migrations & Customized Admin Portal',
        'description': (
            'Complete Django project and hub application featuring structured agricultural models, '
            'customized Django Admin filters, search, live database counts, and administrative controls.'
        ),
        'image': 'https://images.unsplash.com/photo-1527847263472-aa5338d178b8?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'exp3_django_admin',
        'tags': ['Django 6', 'Admin Site', 'SQLite'],
        'icon': 'bi-shield-gear',
    },
    {
        'number': '04',
        'short_title': 'Agriculture Knowledge',
        'title': 'Dynamic Templates & 12 Indian Agriculture Types',
        'subtitle': 'Template Inheritance, Loops & Indian Farming Knowledge',
        'description': (
            'Showcases base.html inheritance, loops, and conditionals across crop directories, farming tips, '
            'seasonal updates, and the 12 Types of Agriculture Practiced in India.'
        ),
        'image': 'https://images.unsplash.com/photo-1709412443558-2a83ec415748?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'exp4_django_templates',
        'tags': ['Django Templates', 'Indian Agriculture', 'Dynamic Filters'],
        'icon': 'bi-braces',
    },
    {
        'number': '05',
        'short_title': 'Crop Management',
        'title': 'Crop Management System (ORM CRUD)',
        'subtitle': 'Create, Read, Update & Delete with SQLite',
        'description': (
            'Full database-backed Crop Management System powered by Django ORM: create new crops, '
            'browse & filter records, edit details, and safely delete records with confirmation.'
        ),
        'image': 'https://images.unsplash.com/photo-1692369584496-3216a88f94c1?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'exp5_crop_list',
        'tags': ['Django ORM', 'Full CRUD', 'SQLite'],
        'icon': 'bi-database-gear',
    },
    {
        'number': '06',
        'short_title': 'User Authentication',
        'title': 'User Signup, Login, Logout & Protected Pages',
        'subtitle': 'Session Management & Password Validation',
        'description': (
            'Built-in Django authentication system featuring nature-themed signup and login views, '
            'password strength validators, session tracking, flash messages, and @login_required routes.'
        ),
        'image': 'https://images.unsplash.com/photo-1713952160156-bb59cac789a9?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'exp6_auth',
        'tags': ['Django Auth', 'Sessions', 'Access Control'],
        'icon': 'bi-person-lock',
    },
    {
        'number': '07',
        'short_title': 'Profile & Avatar Studio',
        'title': 'User Profile Image Management & Validation',
        'subtitle': 'Media Handling, Pillow Verification & Live Previews',
        'description': (
            'Authenticated user profile system supporting avatar upload, replacement, removal, default fallback, '
            'JPG/PNG binary validation via Pillow, file size limits, and instant client-side previews.'
        ),
        'image': 'https://images.unsplash.com/photo-1491497895121-1334fc14d8c9?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'profile',
        'tags': ['ImageField', 'Pillow Validation', 'Media Root'],
        'icon': 'bi-person-bounding-box',
    },
    {
        'number': '08',
        'short_title': 'Records Explorer',
        'title': 'Agricultural Records Explorer (Django Paginator)',
        'subtitle': 'Configurable Pagination & Filter Preservation',
        'description': (
            'Server-side Django Paginator explorer across Crops, Farming Tips, and Registered Farmers with '
            'configurable page sizes, numbered pages, search preservation, and invalid-page handling.'
        ),
        'image': 'https://images.unsplash.com/photo-1758004071806-4e6c85984f51?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'records_explorer',
        'tags': ['Paginator', 'Query Params', 'Efficient SQL'],
        'icon': 'bi-collection',
    },
    {
        'number': '09',
        'short_title': 'Production Readiness',
        'title': 'Django Production Deployment & Security',
        'subtitle': 'Environment Config, WhiteNoise & Hosting Readiness',
        'description': (
            'Production-ready settings using environment variables, WhiteNoise static asset compression, '
            'Gunicorn Procfile, Render blueprint, requirements.txt, and deployment documentation.'
        ),
        'image': 'https://images.unsplash.com/photo-1646928998297-5fb2a10aca27?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'deployment_overview',
        'tags': ['WhiteNoise', 'Gunicorn', 'Env Security'],
        'icon': 'bi-cloud-check',
    },
    {
        'number': '10',
        'short_title': 'Full-Stack & Git',
        'title': 'Integrated Full-Stack Platform & Git Workflow',
        'subtitle': 'End-to-End Integration, Contact, CRUD & Version Control',
        'description': (
            'Unified full-stack platform combining Auth, Profiles, Pagination, CRUD, Indian Agriculture Knowledge, '
            'Contact inquiries, automated testing, and structured main/dev Git branch workflow.'
        ),
        'image': 'https://images.unsplash.com/photo-1788122137592-ea63aa184102?auto=format&fit=crop&w=1200&q=80',
        'url_name': 'solutions_hub',
        'tags': ['Full-Stack', 'Git Workflow', 'End-to-End QA'],
        'icon': 'bi-git',
    },
]
