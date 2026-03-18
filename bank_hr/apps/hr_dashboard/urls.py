from django.urls import path
from . import views

app_name = 'hr_dashboard'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('applications/', views.application_list, name='application_list'),
    path('applications/<int:pk>/review/', views.application_review, name='application_review'),
    path('jobs/', views.job_manage, name='job_manage'),
    path('jobs/create/', views.job_create, name='job_create'),
    path('jobs/<int:pk>/edit/', views.job_edit, name='job_edit'),
    path('reports/', views.reports, name='reports'),
]
