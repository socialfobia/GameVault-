from django import forms
from .models import Game
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

YEARS = [(year, year) for year in range(2026, 1979, -1)]


class GameForm(forms.ModelForm):

    release_year = forms.ChoiceField(
        choices=YEARS,
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

    class Meta:
        model = Game

        fields = [
            'name',
            'developer',
            'genre',
            'release_year',
            'status',
            'rating',
            'description',
            'cover',
            'steam_url'  
        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter game title'
            }),

            'developer': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'developer-select'
            }),

            'genre': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'genre-select'
            }),

            'status': forms.Select(attrs={
                'class': 'form-select'
            }),

            'rating': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 10
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Write something about the game...'
            }),

            'cover': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            
            'steam_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://steampowered.com...'
            }),
        }


class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Email"
        })
    )

    class Meta:
        model = User

        fields = [
            "username",
            "email",
            "password1",
            "password2",
        ]

        widgets = {

            "username": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Username"
            }),

        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Username"
        })

        self.fields["password1"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Password"
        })

        self.fields["password2"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Repeat password"
        })

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar']
        widgets = {
            'avatar': forms.ClearableFileInput(attrs={
                'class': 'form-control form-control-sm bg-dark text-white border-secondary'
            })
        }