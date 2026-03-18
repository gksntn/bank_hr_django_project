from django import forms
from .models import JobPosting


class JobPostingForm(forms.ModelForm):
    class Meta:
        model = JobPosting
        fields = (
            'title', 'department', 'location', 'employment_type',
            'experience_required', 'description', 'requirements',
            'responsibilities', 'salary_min', 'salary_max',
            'status', 'deadline',
        )
        labels = {
            'title': 'Pozisyon Başlığı',
            'department': 'Departman',
            'location': 'Lokasyon',
            'employment_type': 'Çalışma Türü',
            'experience_required': 'Gerekli Deneyim',
            'description': 'İş Tanımı',
            'requirements': 'Gereksinimler',
            'responsibilities': 'Sorumluluklar',
            'salary_min': 'Minimum Maaş (TL)',
            'salary_max': 'Maksimum Maaş (TL)',
            'status': 'Durum',
            'deadline': 'Son Başvuru Tarihi',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'requirements': forms.Textarea(attrs={'rows': 5}),
            'responsibilities': forms.Textarea(attrs={'rows': 5}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }
