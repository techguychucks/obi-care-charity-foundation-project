import json
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.conf import settings
from django.urls import reverse
# --- ADDED FOR EMAIL ---
from django.core.mail import EmailMultiAlternatives, send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
# -----------------------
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
    Donation,
)
from .forms import VolunteerForm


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


# --- NEW FUNCTION TO HANDLE CONTACT FORM SUBMISSION ---
def submit_contact_form(request):
    """
    Handles POST submission of the contact form.
    Sends the message as an email to info@obicare.org and redirects.
    """
    # 1. Ensure the request is a POST request
    if request.method == 'POST':
        # 2. Extract data from the submitted form (POST request)
        name = request.POST.get('name', 'N/A')
        from_email = request.POST.get('email', 'N/A')
        message_body = request.POST.get('message', 'No message content.')

        # 3. Build the email content
        subject = f"New Contact Message from {name} (via Website)"

        email_content = f"You have received a new message from your website contact form.\n\n"
        email_content += f"Sender Name: {name}\n"
        email_content += f"Sender Email: {from_email}\n\n"
        email_content += f"--- Message Body ---\n{message_body}\n--------------------"

        try:
            # 4. Send the email to the specific recipient: info@obicare.org
            send_mail(
                subject,
                email_content,
                settings.DEFAULT_FROM_EMAIL,
                ['info@obicare.org'], # <-- RECIPIENT SET HERE
                fail_silently=False,
            )
            # 5. Success message
            messages.success(request, 'Thank you for your message! We have received it and will get back to you shortly.')
        except Exception as e:
            # 6. Error message
            print(f"Error sending contact email: {e}")
            messages.error(request, 'An error occurred while sending your message. Please try again later.')

        # 7. Always redirect back to the contact page after POST
        return redirect('contact')

    # If not POST, just redirect them back to the contact page
    return redirect('contact')
# --- END NEW FUNCTION ---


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

# NEW: View to render the thank you page
def thankyou(request):
    """
    Renders the thank you page after a successful donation.
    """
    return render(request, 'thankyou.html')


@csrf_exempt
def create_donation(request):
    """
    API endpoint to create a new donation record.
    This view is called asynchronously from the front end.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            amount = data.get('amount')
            is_anonymous = data.get('is_anonymous')

            if is_anonymous:
                donation = Donation.objects.create(
                    amount=amount,
                    is_anonymous=True
                )
            else:
                name = data.get('name')
                email = data.get('email')
                phone = data.get('phone')

                if not all([amount, name, email]):
                    return JsonResponse({'success': False, 'error': 'Missing required fields for a public donation'}, status=400)

                donation = Donation.objects.create(
                    amount=amount,
                    is_anonymous=False,
                    name=name,
                    email=email,
                    phone=phone,
                )
            return JsonResponse({'success': True, 'donation_id': donation.id})

        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)
    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)


@csrf_exempt
def update_donation_status(request):
    """
    API endpoint to update the status of a donation after a successful payment.
    This view is called asynchronously from the front end.

    MODIFIED: Now includes the URL for the success page in the response.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            donation_id = data.get('id')
            transaction_id = data.get('transaction_id')
            gateway = data.get('gateway')

            if not all([donation_id, transaction_id, gateway]):
                return JsonResponse({'success': False, 'error': 'Missing required fields'}, status=400)

            donation = get_object_or_404(Donation, id=donation_id)
            donation.transaction_id = transaction_id
            donation.gateway = gateway
            donation.status = 'successful'
            donation.save()

            # Use reverse() to get the URL for the thankyou page
            thankyou_url = reverse('thankyou')

            # Return the success URL in the JSON response
            return JsonResponse({'success': True, 'redirect_url': thankyou_url})

        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)
    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)


# logger = logging.getLogger(__name__) # Initialize a logger

def volunteer(request):
    """
    Renders the volunteer page and handles form submissions.
    Saves new volunteer applications to the database and sends an email notification.
    """
    # Assuming VolunteerPage and VolunteerOpportunity models are imported
    # from .models import VolunteerPage, VolunteerOpportunity
    # Assuming VolunteerForm is imported
    # from .forms import VolunteerForm

    page = VolunteerPage.objects.get(pk=1)
    # Ensure VolunteerForm is imported
    form = VolunteerForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            volunteer_instance = form.save()

            try:
                # --- EMAIL NOTIFICATION LOGIC ---

                # Context for the email template
                context = {
                    'volunteer': volunteer_instance,
                }

                # 1. Render the HTML version of the email (using the .html template)
                html_content = render_to_string('volunteer_notification_email.html', context)

                # 2. Render the TXT version (using the .txt template for plain text fallback)
                text_content = render_to_string('volunteer_notification_email.txt', context)

                # 3. Define email details
                subject = 'New Volunteer Application Received'

                # Use DEFAULT_FROM_EMAIL from settings as the sender
                sender_email = settings.DEFAULT_FROM_EMAIL

                # ⬅️ SET RECIPIENT EXPLICITLY TO INFO@OBICARE.ORG
                recipient_list = ['info@obicare.org']

                # 4. Create and send the EmailMultiAlternatives object
                email = EmailMultiAlternatives(subject, text_content, sender_email, recipient_list)
                email.attach_alternative(html_content, "text/html")
                email.send()

                messages.success(request, 'Thank you! Your volunteer application has been submitted successfully. We will be in touch soon.')

            except Exception as e:
                # Log the error (if logging is set up) or print it
                # logger.error(f"Error sending volunteer notification email: {e}")
                print(f"Error sending volunteer notification email: {e}")

                # Message success to the user, but note the email issue for the admin
                messages.error(request, 'Your application was saved, but there was a technical issue sending the notification email. We will contact you shortly.')

            return redirect('volunteer')
        else:
            messages.error(request, 'Please correct the errors below.')

    context = {
        'page': page,
        # Assuming VolunteerOpportunity is imported
        'volunteer_options': VolunteerOpportunity.objects.all(),
        'form': form,
    }
    return render(request, 'volunteer.html', context)
