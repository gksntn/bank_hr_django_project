from django.db import models
from django.conf import settings


class Department(models.Model):
    name = models.CharField(max_length=100, verbose_name='Departman Adı')
    code = models.CharField(max_length=10, unique=True, verbose_name='Kod')
    description = models.TextField(blank=True, verbose_name='Açıklama')

    class Meta:
        verbose_name = 'Departman'
        verbose_name_plural = 'Departmanlar'
        ordering = ['name']

    def __str__(self):
        return self.name


class JobPosting(models.Model):
    STATUS_ACTIVE = 'active'
    STATUS_CLOSED = 'closed'
    STATUS_DRAFT = 'draft'

    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Taslak'),
        (STATUS_ACTIVE, 'Aktif'),
        (STATUS_CLOSED, 'Kapalı'),
    ]

    EXPERIENCE_CHOICES = [
        ('0', 'Deneyimsiz / Yeni Mezun'),
        ('1-3', '1-3 Yıl'),
        ('3-5', '3-5 Yıl'),
        ('5-10', '5-10 Yıl'),
        ('10+', '10+ Yıl'),
    ]

    TYPE_CHOICES = [
        ('full_time', 'Tam Zamanlı'),
        ('part_time', 'Yarı Zamanlı'),
        ('internship', 'Staj'),
        ('contract', 'Sözleşmeli'),
    ]

    title = models.CharField(max_length=200, verbose_name='Pozisyon Başlığı')
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='postings', verbose_name='Departman')
    location = models.CharField(max_length=100, default='İstanbul', verbose_name='Lokasyon')
    employment_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='full_time', verbose_name='Çalışma Türü')
    experience_required = models.CharField(max_length=10, choices=EXPERIENCE_CHOICES, default='1-3', verbose_name='Deneyim')
    description = models.TextField(verbose_name='İş Tanımı')
    requirements = models.TextField(verbose_name='Gereksinimler')
    responsibilities = models.TextField(verbose_name='Sorumluluklar')
    salary_min = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='Min. Maaş (TL)')
    salary_max = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='Maks. Maaş (TL)')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_DRAFT, verbose_name='Durum')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='postings_created', verbose_name='Oluşturan')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Oluşturulma Tarihi')
    updated_at = models.DateTimeField(auto_now=True)
    deadline = models.DateField(null=True, blank=True, verbose_name='Son Başvuru Tarihi')

    class Meta:
        verbose_name = 'İş İlanı'
        verbose_name_plural = 'İş İlanları'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} — {self.department}"

    @property
    def application_count(self):
        return self.applications.count()
