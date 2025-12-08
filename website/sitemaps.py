from django.contrib.sitemaps import Sitemap
from django.urls import reverse

# 1. Sitemap for Static (Simple) Pages
class StaticViewSitemap(Sitemap):
    # Set the change frequency and priority for static pages
    priority = 0.5
    changefreq = 'monthly'

    # List the URL names you defined in website/urls.py
    def items(self):
        # IMPORTANT: These names (e.g., 'home', 'about') MUST match the 'name' 
        # attribute in your 'path()' functions in website/urls.py
        return [
            'home', 
            'about', 
            'projects', 
            'success_stories', 
            'news_events', 
            'contact', 
            'donate'
        ]

    # This function uses the name to generate the full URL
    def location(self, item):
        return reverse(item)

# You would add sitemaps for dynamic content (like individual news articles) here later:
# class NewsSitemap(Sitemap):
#     # ... implementation for dynamic content ...
#     pass