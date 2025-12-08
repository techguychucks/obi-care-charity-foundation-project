from django.contrib import admin
from django.urls import path, include, re_path # Added re_path for the robots.txt pattern
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve 

# --- SITEMAP IMPORTS ---
from django.contrib.sitemaps.views import sitemap
from website.sitemaps import StaticViewSitemap 

# Register your sitemap classes here
sitemaps = {
    'static': StaticViewSitemap,
}

urlpatterns = [
    # ----------------------------------------------------
    # --- ROBOTS.TXT URL CONFIGURATION (CORRECTED) ---
    # We use re_path instead of the old 'url' and target STATIC_ROOT
    # ----------------------------------------------------
    re_path(r'^robots\.txt$', serve, {'path': 'robots.txt', 'document_root': settings.STATIC_ROOT}),
    # ----------------------------------------------------

    path('admin/', admin.site.urls),
    
    # Include your website app's URLs
    path('', include('website.urls')),

    # --- SITEMAP URL CONFIGURATION ---
    # This path serves the sitemap XML file at /sitemap.xml
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, 
         name='django.contrib.sitemaps.views.sitemap'),
]

# This block is ESSENTIAL for PythonAnywhere (where settings.DEBUG is False)
if not settings.DEBUG:
    # Add media URL pattern for user-uploaded content (e.g., images)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
    # Add static URL pattern for collected CSS/JS files
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)