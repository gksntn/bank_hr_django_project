from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/jobs/', permanent=False), name='home'),
    path('accounts/', include('apps.accounts.urls', namespace='accounts')),
    path('jobs/', include('apps.jobs.urls', namespace='jobs')),
    path('applications/', include('apps.applications.urls', namespace='applications')),
    path('dashboard/', include('apps.hr_dashboard.urls', namespace='hr_dashboard')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
