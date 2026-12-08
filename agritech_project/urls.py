"""
URL configuration for agritech_project project.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

admin.site.site_header = "AgriTech Learning Hub — Site Administration"
admin.site.site_title = "AgriTech Admin Portal"
admin.site.index_title = "Agricultural Records & Platform Management"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('hub.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
else:
    urlpatterns += [
        re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    ]
