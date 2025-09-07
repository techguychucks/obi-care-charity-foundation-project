import datetime
from django.db import models
from django.utils import timezone
from django.utils.text import slugify
from ckeditor.fields import RichTextField

# Abstract base class for pages
class Page(models.Model):
    hero_title = models.CharField(max_length=200, default='Welcome',
                                  help_text='Main heading for the page hero section.')
    hero_subtitle = models.CharField(max_length=200, default='Empowering the future, one step at a time.',
                                     help_text='Subheading for the page hero section.')
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        
    def __str__(self):
        return self.hero_title

# Content models
class Project(models.Model):
    """A model to store project information."""
    title = models.CharField(max_length=255)
    slug = models.SlugField(blank=True)
    location = models.CharField(max_length=255)
    start_date = models.DateField(default=timezone.now)
    is_completed = models.BooleanField(default=False)
    description = RichTextField()
    featured_image = models.ImageField(upload_to='project_images/', null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Projects'

class SuccessStory(models.Model):
    """A model to store individual success stories."""
    name = models.CharField(max_length=255, default='Beneficiary Name')
    location = models.CharField(max_length=255, default='Location')
    title = models.CharField(max_length=255)
    content = RichTextField()
    published_date = models.DateField(default=timezone.now)
    featured_image = models.ImageField(upload_to='success_stories/', null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.title}"

    class Meta:
        verbose_name_plural = 'Success Stories'

class NewsEvent(models.Model):
    """A model to store news and events."""
    title = models.CharField(max_length=255)
    slug = models.SlugField(blank=True)
    content = RichTextField()
    published_date = models.DateField(default=timezone.now)
    featured_image = models.ImageField(upload_to='news_images/', null=True, blank=True)
    excerpt = RichTextField(blank=True, help_text="A short summary for the news card.")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'News & Events'

class GalleryItem(models.Model):
    """A model to store images and videos for a news event gallery."""
    news_event = models.ForeignKey(NewsEvent, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='news_galleries/images/', null=True, blank=True)
    video_file = models.FileField(upload_to='news_galleries/videos/', null=True, blank=True)
    video_url = models.URLField(max_length=200, null=True, blank=True, help_text="Provide a YouTube, Vimeo, or Facebook video URL")
    caption = models.CharField(max_length=255, blank=True)
    
    def __str__(self):
        return f"Gallery item for {self.news_event.title}"
    
    class Meta:
        verbose_name_plural = "Gallery Items"

# Page content models
class AboutUsPage(models.Model):
    """A model to store all content for the About Us page."""
    hero_title = models.CharField(max_length=255, default='About Us')
    hero_subtitle = models.CharField(max_length=255, default='Committed to empowering communities and transforming lives.')
    foundation_about_text = RichTextField(default='The Obi-Care Foundation is a non-profit organization dedicated to empowering Nigerian communities by providing essential support in healthcare, education, and social welfare. We strive to create sustainable development and self-reliance, ensuring a brighter future for generations to come.')
    mission_title = models.CharField(max_length=255, default='Our Mission')
    mission_text = RichTextField(default='The Obi-Care Foundation is dedicated to empowering Nigerian communities by providing essential support in healthcare, education, and social welfare. We strive to create sustainable development and self-reliance, ensuring a brighter future for generations to come.')
    vision_title = models.CharField(max_length=255, default='Our Vision')
    vision_text = RichTextField(default='To be a leading catalyst for positive change, where every individual has the opportunity to thrive, regardless of their circumstances. We envision a Nigeria where communities are resilient, educated, and equipped to overcome challenges.')
    aims_title = models.CharField(max_length=255, default='Our Aims', help_text="The title for the Aims section.")
    founder_name = models.CharField(max_length=255, default='Dr. Adaobi Nnamdi')
    founder_bio = RichTextField(default='Dr. Adaobi Nnamdi is a physician and philanthropist with a deep-rooted passion for social justice and community development. Born and raised in Anambra State, she witnessed firsthand the challenges faced by underserved communities. This experience ignited a lifelong commitment to improving health outcomes and educational opportunities for all.')
    
    class Meta:
        verbose_name_plural = 'About Us Pages'
    
    def __str__(self):
        return "About Us Page Content"

class ContactUsPage(models.Model):
    """A model to store all contact information for the Contact Us page."""
    hero_title = models.CharField(max_length=255, default='Get in Touch')
    hero_subtitle = models.CharField(max_length=255, default="We'd love to hear from you. Reach out with your questions or to learn how you can get involved.")
    contact_title = models.CharField(max_length=255, default='Contact Information')
    address = models.CharField(max_length=255, default='123 Charity Drive, Ikeja, Lagos, Nigeria')
    email = models.EmailField(default='contact@obicares.org')
    phone = models.CharField(max_length=20, default='+234 800 123 4567')
    class Meta:
        verbose_name_plural = 'Contact Us Pages'
    def __str__(self):
        return "Contact Us Page Content"

class SuccessStoriesPage(models.Model):
    """A model to store content for the Success Stories page."""
    hero_title = models.CharField(max_length=255, default='Success Stories')
    hero_subtitle = models.CharField(max_length=255, default='Witness the lasting change you help create.')
    main_heading = models.CharField(max_length=255, default='Inspiring Transformations')
    
    class Meta:
        verbose_name_plural = 'Success Stories Pages'

    def __str__(self):
        return "Success Stories Page Content"

class CoreValue(models.Model):
    """A model to store a single core value."""
    title = models.CharField(max_length=255)
    description = RichTextField()
    icon_class = models.CharField(max_length=255, help_text="e.g., fas fa-heart")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Core Values'

class TeamMember(models.Model):
    """A model to store a single team member."""
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)
    bio = RichTextField()
    image = models.ImageField(upload_to='team/')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = 'Team Members'

class VolunteerPage(models.Model):
    """A model to store content for the Volunteer page."""
    hero_title = models.CharField(max_length=255, default='Become a Volunteer')
    hero_subtitle = models.CharField(max_length=255, default='Your time and skills are invaluable to our mission.')
    opportunities_title = models.CharField(max_length=255, default='Our Volunteer Opportunities')
    opportunities_subtitle = models.CharField(max_length=255, default='Join our team and help us make a difference in health, education, and community empowerment.')
    form_title = models.CharField(max_length=255, default='Sign Up to Volunteer')
    button_text = models.CharField(max_length=255, default='Submit Volunteer Application')

    class Meta:
        verbose_name_plural = 'Volunteer Pages'

    def __str__(self):
        return "Volunteer Page Content"

class VolunteerOpportunity(models.Model):
    """A model to store a single volunteer opportunity."""
    page = models.ForeignKey(VolunteerPage, on_delete=models.CASCADE, related_name='opportunities')
    title = models.CharField(max_length=255)
    description = RichTextField()
    icon_class = models.CharField(max_length=255, help_text="e.g., fas fa-book-open")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Volunteer Opportunities'

class DonatePage(models.Model):
    """A model to store all content for the Donate page."""
    hero_title = models.CharField(max_length=255, default='Make a Donation')
    hero_subtitle = models.CharField(max_length=255, default='Your support is a catalyst for change. Every contribution, big or small, helps us transform lives and empower communities.')
    options_title = models.CharField(max_length=255, default='Choose Your Donation')
    options_subtitle = models.CharField(max_length=255, default='Your contribution goes directly to funding our core programs and initiatives.')
    form_title = models.CharField(max_length=255, default='Or, Enter a Custom Amount')
    button_text = models.CharField(max_length=255, default='Donate Now')

    class Meta:
        verbose_name_plural = 'Donate Pages'

    def __str__(self):
        return "Donate Page Content"

class DonationOption(models.Model):
    """A model to store a single donation amount option."""
    page = models.ForeignKey(DonatePage, on_delete=models.CASCADE, related_name='options')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = RichTextField()
    icon_class = models.CharField(max_length=255, help_text="e.g., fas fa-hand-holding-usd")

    def __str__(self):
        return f"N{self.amount}"

    class Meta:
        verbose_name_plural = 'Donation Options'

# New model for Aims
class Aim(models.Model):
    """Model for individual aims of the foundation."""
    ICON_CHOICES = [
        ('social_amenities', 'Infrastructure / Living Standards'),
        ('gender_equality', 'Gender Equality'),
        ('socio_political', 'Socio-Political Advancement'),
        ('healthcare', 'Healthcare'),
        ('education', 'Education'),
    ]

    about_page = models.ForeignKey(AboutUsPage, related_name='aims', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, choices=ICON_CHOICES, default='social_amenities')
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Aims'

# New model to store volunteer application form data
class Volunteer(models.Model):
    """A model to store volunteer sign-up information."""
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    skills = models.TextField(blank=True, null=True, max_length=250)
    joined_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    class Meta:
        verbose_name = "Volunteer"
        verbose_name_plural = "Volunteers"
        ordering = ['-joined_date']

# New model to store donation information
class Donation(models.Model):
    """A model to store donation information."""
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_id = models.CharField(max_length=255, blank=True, null=True)
    gateway = models.CharField(max_length=50, blank=True, null=True)
    is_anonymous = models.BooleanField(default=False)
    name = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    status = models.CharField(max_length=20, default='pending')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        if self.is_anonymous:
            return f'Anonymous Donation of N{self.amount}'
        return f'Donation of N{self.amount} by {self.name or "Anonymous"}'
    
    class Meta:
        verbose_name_plural = 'Donations'
        ordering = ['-created_at']
