from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User


class ApplicantRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, label='Ad')
    last_name = forms.CharField(max_length=50, label='Soyad')
    email = forms.EmailField(label='E-posta')
    phone = forms.CharField(max_length=20, label='Telefon')

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.ROLE_APPLICANT
        user.email = self.cleaned_data['email']
        user.phone = self.cleaned_data['phone']
        if commit:
            user.save()
        return user


class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(label='Kullanıcı Adı veya E-posta')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password'].label = 'Şifre'


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'phone', 'profile_photo')
        labels = {
            'first_name': 'Ad',
            'last_name': 'Soyad',
            'email': 'E-posta',
            'phone': 'Telefon',
            'profile_photo': 'Profil Fotoğrafı',
        }
