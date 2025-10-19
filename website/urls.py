from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects, name='projects'),
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
    path('success-stories/', views.success_stories, name='success_stories'),
    path('news/', views.news_events, name='news_events'),
    path('news/<int:pk>/', views.news_detail, name='news_detail'),
    path('contact/', views.contact, name='contact'),
    path('contact/submit/', views.submit_contact_form, name='submit_contact_form'),
    path('donate/', views.donate, name='donate'),
    path('donate/thankyou/', views.thankyou, name='thankyou'), # New URL pattern for the thank you page
    path('volunteer/', views.volunteer, name='volunteer'),
    path('api/donations/create/', views.create_donation, name='create_donation'),
    path('api/donations/update_status/', views.update_donation_status, name='update_donation_status'),
]
