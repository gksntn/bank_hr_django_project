from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_APPLICANT = 'applicant'
    ROLE_HR = 'hr'
    ROLE_MANAGER = 'manager'

    ROLE_CHOICES = [
        (ROLE_APPLICANT, 'Aday'),
        (ROLE_HR, 'İK Uzmanı'),
        (ROLE_MANAGER, 'Yönetici'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_APPLICANT)
    phone = models.CharField(max_length=20, blank=True)
    profile_photo = models.ImageField(upload_to='profiles/', blank=True, null=True)
    department = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name = 'Kullanıcı'
        verbose_name_plural = 'Kullanıcılar'

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    @property
    def is_hr_staff(self):
        return self.role in [self.ROLE_HR, self.ROLE_MANAGER]

    @property
    def is_applicant(self):
        return self.role == self.ROLE_APPLICANT
