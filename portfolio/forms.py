from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    subject = forms.CharField(
        label="Assuntu",
        max_length=200,
        required=True,
    )

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]