from django import forms
from .models import Application, ApplicationNote


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = (
            'cover_letter', 'resume', 'linkedin_url', 'portfolio_url',
            'education_level', 'university', 'graduation_year',
            'years_of_experience', 'current_company',
        )
        labels = {
            'cover_letter': 'Ön Yazı',
            'resume': 'CV (PDF formatında)',
            'linkedin_url': 'LinkedIn Profil Adresi',
            'portfolio_url': 'Portfolio / GitHub Adresi',
            'education_level': 'Eğitim Düzeyi',
            'university': 'Mezun Olduğunuz Üniversite',
            'graduation_year': 'Mezuniyet Yılı',
            'years_of_experience': 'Toplam Deneyim (Yıl)',
            'current_company': 'Mevcut Çalıştığınız Şirket',
        }
        widgets = {
            'cover_letter': forms.Textarea(attrs={'rows': 6, 'placeholder': 'Kendinizi ve bu pozisyona başvurma nedeninizi kısaca anlatın...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['resume'].widget.attrs.update({'accept': '.pdf'})
        self.fields['linkedin_url'].required = False
        self.fields['portfolio_url'].required = False
        self.fields['university'].required = False
        self.fields['graduation_year'].required = False
        self.fields['current_company'].required = False


class HRStatusUpdateForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ('status', 'rating', 'hr_notes', 'assigned_to', 'interview_date')
        labels = {
            'status': 'Başvuru Durumu',
            'rating': 'Aday Puanı',
            'hr_notes': 'İK Notları (İç kullanım)',
            'assigned_to': 'Sorumlu İK Uzmanı',
            'interview_date': 'Mülakat Tarihi',
        }
        widgets = {
            'hr_notes': forms.Textarea(attrs={'rows': 4}),
            'interview_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }


class ApplicationNoteForm(forms.ModelForm):
    class Meta:
        model = ApplicationNote
        fields = ('content',)
        labels = {'content': 'Not Ekle'}
        widgets = {'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'İç not ekleyin...'})}
