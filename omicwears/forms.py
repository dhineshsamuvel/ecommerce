from django import forms
from .models import ContactForm

class ContactForm1(forms.ModelForm):
    class Meta:
        model = ContactForm
        fields = ['name', 'email', 'phone', 'address']  