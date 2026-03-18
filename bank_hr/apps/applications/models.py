from django.db import models
from django.conf import settings
from apps.jobs.models import JobPosting


class Application(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_REVIEWING = 'reviewing'
    STATUS_INTERVIEW = 'interview'
    STATUS_OFFER = 'offer'
    STATUS_ACCEPTED = 'accepted'
    STATUS_REJECTED = 'rejected'
    STATUS_WITHDRAWN = 'withdrawn'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Beklemede'),
        (STATUS_REVIEWING, 'İnceleniyor'),
        (STATUS_INTERVIEW, 'Mülakata Davet Edildi'),
        (STATUS_OFFER, 'Teklif Yapıldı'),
        (STATUS_ACCEPTED, 'Kabul Edildi'),
        (STATUS_REJECTED, 'Reddedildi'),
        (STATUS_WITHDRAWN, 'Geri Çekildi'),
    ]

    EDUCATION_CHOICES = [
        ('high_school', 'Lise'),
        ('associate', 'Ön Lisans'),
        ('bachelor', 'Lisans'),
        ('master', 'Yüksek Lisans'),
        ('phd', 'Doktora'),
    ]

    job = models.ForeignKey(JobPosting, on_delete=models.CASCADE, related_name='applications', verbose_name='İlan')
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications', verbose_name='Aday')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING, verbose_name='Durum')

    # Personal info
    cover_letter = models.TextField(verbose_name='Ön Yazı')
    resume = models.FileField(upload_to='resumes/%Y/%m/', verbose_name='CV (PDF)')
    linkedin_url = models.URLField(blank=True, verbose_name='LinkedIn')
    portfolio_url = models.URLField(blank=True, verbose_name='Portfolio')

    # Background
    education_level = models.CharField(max_length=20, choices=EDUCATION_CHOICES, verbose_name='Eğitim Düzeyi')
    university = models.CharField(max_length=150, blank=True, verbose_name='Üniversite')
    graduation_year = models.IntegerField(null=True, blank=True, verbose_name='Mezuniyet Yılı')
    years_of_experience = models.IntegerField(default=0, verbose_name='Deneyim (Yıl)')
    current_company = models.CharField(max_length=150, blank=True, verbose_name='Mevcut Şirket')

    # HR fields
    hr_notes = models.TextField(blank=True, verbose_name='İK Notları')
    rating = models.IntegerField(null=True, blank=True, choices=[(i, i) for i in range(1, 6)], verbose_name='Puan (1-5)')
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='assigned_applications', verbose_name='Sorumlu İK'
    )
    interview_date = models.DateTimeField(null=True, blank=True, verbose_name='Mülakat Tarihi')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Başvuru Tarihi')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Başvuru'
        verbose_name_plural = 'Başvurular'
        ordering = ['-created_at']
        unique_together = ('job', 'applicant')

    def __str__(self):
        return f"{self.applicant.get_full_name()} → {self.job.title}"

    @property
    def status_color(self):
        colors = {
            self.STATUS_PENDING: 'secondary',
            self.STATUS_REVIEWING: 'info',
            self.STATUS_INTERVIEW: 'primary',
            self.STATUS_OFFER: 'warning',
            self.STATUS_ACCEPTED: 'success',
            self.STATUS_REJECTED: 'danger',
            self.STATUS_WITHDRAWN: 'dark',
        }
        return colors.get(self.status, 'secondary')


class ApplicationNote(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='notes')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField(verbose_name='Not')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Başvuru Notu'
        verbose_name_plural = 'Başvuru Notları'
        ordering = ['-created_at']
