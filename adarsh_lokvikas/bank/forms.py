from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'phone', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'आपले पूर्ण नाव', 'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'placeholder': 'मोबाईल नंबर', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ईमेल (ऐच्छिक)', 'class': 'form-input'}),
            'subject': forms.TextInput(attrs={'placeholder': 'विषय', 'class': 'form-input'}),
            'message': forms.Textarea(attrs={'placeholder': 'आपला संदेश...', 'rows': 5, 'class': 'form-input'}),
        }
        labels = {
            'name': 'नाव *',
            'phone': 'फोन *',
            'email': 'ईमेल',
            'subject': 'विषय',
            'message': 'संदेश *',
        }
