from django import forms
from .models import Volunteer

class VolunteerForm(forms.ModelForm):
    """
    A form for creating a new Volunteer application.
    This form is linked to the Volunteer model.
    """
    class Meta:
        # Link this form to the Volunteer model
        model = Volunteer
        # Specify the fields that should be included in the form
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'skills']
