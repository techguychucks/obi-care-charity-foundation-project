from django.contrib import admin
from .models import (
    Project,
    SuccessStory,
    NewsEvent,
    AboutUsPage,
    ContactUsPage,
    SuccessStoriesPage,
    CoreValue,
    TeamMember,
    DonatePage,
    DonationOption,
    VolunteerPage,
    VolunteerOpportunity,
    GalleryItem,
    Aim, 
    Volunteer,  # New import for the Volunteer model
)

# Inline models for managing related objects on the same page
class GalleryItemInline(admin.StackedInline):
    model = GalleryItem
    extra = 1
    fields = ('image', 'video_file', 'video_url', 'caption')

class DonationOptionInline(admin.StackedInline):
    model = DonationOption
    extra = 1 # Number of extra forms to display

class VolunteerOpportunityInline(admin.StackedInline):
    model = VolunteerOpportunity
    extra = 1 # Number of extra forms to display

# New inline class for managing Aims on the AboutUsPage
class AimInline(admin.StackedInline):
    model = Aim
    extra = 1

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'start_date', 'is_completed')
    list_filter = ('is_completed', 'start_date')
    search_fields = ('title', 'location')

@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    # Updated list_display to show name and location
    list_display = ('name', 'location', 'title', 'published_date')
    list_filter = ('published_date',)
    # Updated search_fields to include name and location
    search_fields = ('name', 'location', 'title')

@admin.register(NewsEvent)
class NewsEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_date')
    list_filter = ('published_date',)
    search_fields = ('title',)
    fields = ('title', 'content', 'published_date', 'featured_image', 'excerpt')
    inlines = [GalleryItemInline]

@admin.register(AboutUsPage)
class AboutUsPageAdmin(admin.ModelAdmin):
    list_display = ('hero_title', 'mission_title', 'vision_title')
    fields = (
        'hero_title', 'hero_subtitle',
        'foundation_about_text',
        'mission_title', 'mission_text',
        'vision_title', 'vision_text',
        'aims_title', # We still need the title for the section
        'founder_name', 'founder_bio',
    )
    # The new AimInline is added here
    inlines = [AimInline]
    # This prevents users from adding new About Us pages, as there should only be one.
    def has_add_permission(self, request):
        return not AboutUsPage.objects.exists()

@admin.register(ContactUsPage)
class ContactUsPageAdmin(admin.ModelAdmin):
    list_display = ('hero_title', 'contact_title')
    fields = (
        'hero_title', 'hero_subtitle',
        'contact_title', 'address', 'email', 'phone'
    )
    # This prevents users from adding new Contact Us pages, as there should only be one.
    def has_add_permission(self, request):
        return not ContactUsPage.objects.exists()

@admin.register(DonatePage)
class DonatePageAdmin(admin.ModelAdmin):
    list_display = ('hero_title', 'options_title')
    fields = (
        'hero_title', 'hero_subtitle',
        'options_title', 'options_subtitle',
        'form_title', 'button_text',
    )
    inlines = [DonationOptionInline]
    # This prevents users from adding new Donate Pages, as there should only be one.
    def has_add_permission(self, request):
        return not DonatePage.objects.exists()

@admin.register(VolunteerPage)
class VolunteerPageAdmin(admin.ModelAdmin):
    list_display = ('hero_title', 'opportunities_title')
    fields = (
        'hero_title', 'hero_subtitle',
        'opportunities_title', 'opportunities_subtitle',
        'form_title', 'button_text',
    )
    inlines = [VolunteerOpportunityInline]
    # This prevents users from adding new Volunteer Pages, as there should only be one.
    def has_add_permission(self, request):
        return not VolunteerPage.objects.exists()

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Volunteer model.
    """
    list_display = ('first_name', 'last_name', 'email', 'phone_number', 'joined_date')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('joined_date',)
    readonly_fields = ('joined_date',)
