from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import (
    Project,
    SuccessStory,
    NewsEvent,
    AboutUsPage,
    ContactUsPage,
    SuccessStoriesPage,
    DonatePage,
    DonationOption,
    VolunteerPage,
    VolunteerOpportunity,
    GalleryItem,
    Aim,
    Volunteer,
)
from .forms import VolunteerForm
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings

def home(request):
    """
    Renders the home page, displaying the three most recent news events,
    a limited number of upcoming projects, and a limited number of success stories.
    """
    news_articles = NewsEvent.objects.all().order_by('-published_date')[:3]
    
    # CORRECTED: The Project model does not have a 'published_date' field.
    # We now sort by 'start_date' and 'id' instead.
    upcoming_projects = Project.objects.filter(is_completed=False).order_by('start_date', 'id')[:2]
    
    # This query is correct because the SuccessStory model has 'published_date'
    testimonials = SuccessStory.objects.all().order_by('-published_date')[:3]

    context = {
        'news_articles': news_articles,
        'upcoming_projects': upcoming_projects,
        'testimonials': testimonials,
    }
    return render(request, 'index.html', context)

def about(request):
    """
    Renders the about page, fetching content from the database.
    If no AboutUsPage object exists, it creates one with default content.
    """
    try:
        page = AboutUsPage.objects.get(pk=1)
    except AboutUsPage.DoesNotExist:
        page = AboutUsPage.objects.create()

    # Get all Aim objects associated with the AboutUsPage
    aims = Aim.objects.filter(about_page=page)

    context = {
        'page': page,
        'aims': aims, # Add the aims to the context
    }
    return render(request, 'about.html', context)

def projects(request):
    """
    Renders the projects page, displaying all projects from the database, separated into
    completed and upcoming projects.
    """
    completed_projects = Project.objects.filter(is_completed=True).order_by('-start_date')
    upcoming_projects = Project.objects.filter(is_completed=False).order_by('start_date')
    
    context = {
        'completed_projects': completed_projects,
        'upcoming_projects': upcoming_projects,
    }
    return render(request, 'projects.html', context)

def project_detail(request, pk):
    """
    Renders the detail page for a single project.
    """
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'project_detail.html', {'project': project})

def success_stories(request):
    """
    Renders the success stories page, fetching all content from the database.
    """
    try:
        page = SuccessStoriesPage.objects.get(pk=1)
    except SuccessStoriesPage.DoesNotExist:
        page = SuccessStoriesPage.objects.create()

    stories = SuccessStory.objects.all()
    context = {
        'page': page,
        'stories': stories,
    }
    return render(request, 'success_stories.html', context)

def news_events(request):
    news_articles = NewsEvent.objects.all().order_by('-published_date')
    return render(request, 'news_events.html', {'news_articles': news_articles})

def news_detail(request, pk):
    """
    Renders a single news article and its associated gallery items.
    """
    news_article = get_object_or_404(NewsEvent, pk=pk)
    
    # Updated: Fetch gallery items using the correct related_name 'gallery'
    gallery_items = news_article.gallery.all()

    context = {
        'news_article': news_article,
        'gallery_items': gallery_items,
    }
    return render(request, 'news_detail.html', context)

def contact(request):
    """
    Renders the contact page, fetching contact information from the database.
    If no ContactUsPage object exists, it creates one with default content.
    """
    try:
        page = ContactUsPage.objects.get(pk=1)
    except ContactUsPage.DoesNotExist:
        page = ContactUsPage.objects.create()
    return render(request, 'contact.html', {'page': page})

def donate(request):
    """
    Renders the donate page, fetching content from the database.
    If no DonatePage object exists, it creates one with default content.
    """
    try:
        page = DonatePage.objects.get(pk=1)
    except DonatePage.DoesNotExist:
        page = DonatePage.objects.create()

    donations = DonationOption.objects.all()
    
    context = {
        'page': page,
        'donations': donations,
    }
    return render(request, 'donate.html', context)

def volunteer(request):
    """
    Renders the volunteer page and handles form submissions.
    Saves new volunteer applications to the database and sends an email notification.
    """
    page = VolunteerPage.objects.get(pk=1)
    form = VolunteerForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            volunteer_instance = form.save()
            messages.success(request, 'Thank you! Your volunteer application has been submitted successfully.')
            
            # --- EMAIL NOTIFICATION LOGIC ---
            subject = 'New Volunteer Application Received'
            
            # Use a template to render the email body
            message = render_to_string('volunteer_notification_email.txt', {
                'volunteer': volunteer_instance,
            })
            
            sender_email = settings.DEFAULT_FROM_EMAIL
            recipient_list = [settings.NOTIFICATION_EMAIL]
            
            try:
                send_mail(subject, message, sender_email, recipient_list, fail_silently=False)
            except Exception as e:
                # Log the error but don't stop the user from submitting the form
                print(f"Error sending email: {e}")

            return redirect('volunteer')
        else:
            messages.error(request, 'Please correct the errors below.')
    
    context = {
        'page': page,
        'volunteer_options': VolunteerOpportunity.objects.all(), # Simplified the variable assignment
        'form': form,
    }
    return render(request, 'volunteer.html', context)
