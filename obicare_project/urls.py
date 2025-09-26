from django.contrib import admin
from django.urls import path, include

# Imports necessary for serving media/static files
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include all URLs from your 'website' app
    path('', include('website.urls')),
]

# This block is ESSENTIAL for PythonAnywhere (where settings.DEBUG is False).
# It tells Django where to find your admin-uploaded images and static files.
if not settings.DEBUG:
    # Add media URL pattern for content uploaded via admin/forms
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
    # Add static URL pattern for collected CSS/JS files
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
