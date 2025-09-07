import csv
from django.contrib import admin
from django.http import HttpResponse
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
    Volunteer,
    Donation,
)

# --- INLINE ADMIN CLASSES ---

class GalleryItemInline(admin.TabularInline):
    """Inline for GalleryItem to be managed from the NewsEvent admin page."""
    model = GalleryItem
    extra = 1

class DonationOptionInline(admin.TabularInline):
    """Inline for DonationOption to be managed from the DonatePage admin page."""
    model = DonationOption
    extra = 1

class VolunteerOpportunityInline(admin.TabularInline):
    """Inline for VolunteerOpportunity to be managed from the VolunteerPage admin page."""
    model = VolunteerOpportunity
    extra = 1

class AimInline(admin.TabularInline):
    """Inline for Aim to be managed from the AboutUsPage admin page."""
    model = Aim
    extra = 1

# --- MAIN ADMIN CLASSES ---

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin configuration for the Project model."""
    list_display = ('title', 'location', 'start_date', 'is_completed')
    list_filter = ('is_completed', 'start_date')
    search_fields = ('title', 'location')
    date_hierarchy = 'start_date'

@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    """Admin configuration for the SuccessStory model."""
    list_display = ('name', 'location', 'title', 'published_date')
    list_filter = ('published_date',)
    search_fields = ('name', 'location', 'title')
    date_hierarchy = 'published_date'

@admin.register(NewsEvent)
class NewsEventAdmin(admin.ModelAdmin):
    """Admin configuration for the NewsEvent model with inline GalleryItems."""
    list_display = ('title', 'published_date')
    list_filter = ('published_date',)
    search_fields = ('title',)
    inlines = [GalleryItemInline]
    date_hierarchy = 'published_date'

@admin.register(AboutUsPage)
class AboutUsPageAdmin(admin.ModelAdmin):
    """Admin configuration for the AboutUsPage model with inline Aims."""
    list_display = ('hero_title', 'mission_title', 'vision_title')
    inlines = [AimInline]
    
    def has_add_permission(self, request):
        """Prevents adding more than one AboutUsPage object."""
        return not AboutUsPage.objects.exists()

@admin.register(ContactUsPage)
class ContactUsPageAdmin(admin.ModelAdmin):
    """Admin configuration for the ContactUsPage model."""
    list_display = ('hero_title', 'contact_title', 'email', 'phone')
    
    def has_add_permission(self, request):
        """Prevents adding more than one ContactUsPage object."""
        return not ContactUsPage.objects.exists()

@admin.register(SuccessStoriesPage)
class SuccessStoriesPageAdmin(admin.ModelAdmin):
    """Admin configuration for the SuccessStoriesPage model."""
    list_display = ('hero_title', 'hero_subtitle')
    
    def has_add_permission(self, request):
        """Prevents adding more than one SuccessStoriesPage object."""
        return not SuccessStoriesPage.objects.exists()

@admin.register(CoreValue)
class CoreValueAdmin(admin.ModelAdmin):
    """Admin configuration for the CoreValue model."""
    list_display = ('title', 'icon_class')
    search_fields = ('title',)

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    """Admin configuration for the TeamMember model."""
    list_display = ('name', 'role')
    search_fields = ('name', 'role')

@admin.register(DonatePage)
class DonatePageAdmin(admin.ModelAdmin):
    """Admin configuration for the DonatePage model with inline DonationOptions."""
    list_display = ('hero_title', 'options_title')
    inlines = [DonationOptionInline]
    
    def has_add_permission(self, request):
        """Prevents adding more than one DonatePage object."""
        return not DonatePage.objects.exists()

@admin.register(DonationOption)
class DonationOptionAdmin(admin.ModelAdmin):
    """Admin configuration for the DonationOption model."""
    list_display = ('amount', 'description')
    list_editable = ('description',)

@admin.register(VolunteerPage)
class VolunteerPageAdmin(admin.ModelAdmin):
    """Admin configuration for the VolunteerPage model with inline VolunteerOpportunities."""
    list_display = ('hero_title', 'opportunities_title')
    inlines = [VolunteerOpportunityInline]
    
    def has_add_permission(self, request):
        """Prevents adding more than one VolunteerPage object."""
        return not VolunteerPage.objects.exists()

@admin.register(VolunteerOpportunity)
class VolunteerOpportunityAdmin(admin.ModelAdmin):
    """Admin configuration for the VolunteerOpportunity model."""
    list_display = ('title', 'icon_class')
    search_fields = ('title',)

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Volunteer model.
    Read-only view to prevent accidental edits of submitted applications.
    """
    list_display = ('first_name', 'last_name', 'email', 'phone_number', 'joined_date')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('joined_date',)
    readonly_fields = [field.name for field in Volunteer._meta.get_fields()]

    def has_add_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Donation model.
    Read-only view to prevent accidental edits and includes CSV export.
    """
    list_display = ('get_name', 'amount', 'status', 'gateway', 'is_anonymous', 'created_at')
    list_filter = ('status', 'is_anonymous')
    search_fields = ('name', 'email', 'transaction_id')
    readonly_fields = [field.name for field in Donation._meta.get_fields()]
    
    def get_name(self, obj):
        if obj.is_anonymous:
            return "Anonymous"
        return obj.name
    get_name.short_description = 'Name'

    def export_as_csv(self, request, queryset):
        """A simple CSV export action for donations."""
        meta = self.model._meta
        field_names = [field.name for field in meta.fields]
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename=donations.csv'
        writer = csv.writer(response)

        writer.writerow(field_names)
        for obj in queryset:
            row = writer.writerow([getattr(obj, field) for field in field_names])
        return response
    
    actions = ["export_as_csv"]

    def has_add_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False
