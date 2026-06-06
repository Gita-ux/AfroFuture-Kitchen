from django import forms
from .models import Reservation, MessageContact
from datetime import date


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['nom', 'telephone', 'email', 'date', 'heure', 'nombre_personnes', 'message']
        widgets = {
            'nom': forms.TextInput(attrs={
                'placeholder': 'Votre nom complet',
                'class': 'form-input'
            }),
            'telephone': forms.TextInput(attrs={
                'placeholder': '+237 6XX XXX XXX',
                'class': 'form-input'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'votre@email.com',
                'class': 'form-input'
            }),
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-input',
                'min': str(date.today()),
            }),
            'heure': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-input',
            }),
            'nombre_personnes': forms.NumberInput(attrs={
                'min': 1,
                'max': 20,
                'class': 'form-input'
            }),
            'message': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Allergies, occasion spéciale, préférences de table...',
                'class': 'form-input form-textarea'
            }),
        }

    def clean_date(self):
        d = self.cleaned_data['date']
        if d < date.today():
            raise forms.ValidationError("La date doit être dans le futur.")
        return d


class ContactForm(forms.ModelForm):
    class Meta:
        model = MessageContact
        fields = ['nom', 'email', 'sujet', 'message']
        widgets = {
            'nom': forms.TextInput(attrs={'placeholder': 'Votre nom', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'votre@email.com', 'class': 'form-input'}),
            'sujet': forms.TextInput(attrs={'placeholder': 'Sujet', 'class': 'form-input'}),
            'message': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Votre message...',
                'class': 'form-input form-textarea'
            }),
        }