from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from apps.jobs.models import JobPosting
from .models import Application
from .forms import ApplicationForm


@login_required
def apply(request, job_pk):
    job = get_object_or_404(JobPosting, pk=job_pk, status=JobPosting.STATUS_ACTIVE)

    if not request.user.is_applicant:
        messages.error(request, 'Yalnızca adaylar iş ilanlarına başvurabilir.')
        return redirect('jobs:detail', pk=job_pk)

    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, 'Bu ilana zaten başvurdunuz.')
        return redirect('applications:my_applications')

    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()
            messages.success(request, f'"{job.title}" pozisyonuna başvurunuz alındı. Başarılar!')
            return redirect('applications:my_applications')
    else:
        form = ApplicationForm()

    return render(request, 'applications/apply.html', {'form': form, 'job': job})


@login_required
def my_applications(request):
    applications = Application.objects.filter(
        applicant=request.user
    ).select_related('job', 'job__department').order_by('-created_at')
    return render(request, 'applications/my_applications.html', {'applications': applications})


@login_required
def application_detail(request, pk):
    application = get_object_or_404(Application, pk=pk)
    if application.applicant != request.user and not request.user.is_hr_staff:
        raise PermissionDenied
    return render(request, 'applications/detail.html', {'application': application})


@login_required
def withdraw(request, pk):
    application = get_object_or_404(Application, pk=pk, applicant=request.user)
    if request.method == 'POST':
        application.status = Application.STATUS_WITHDRAWN
        application.save()
        messages.info(request, 'Başvurunuz geri çekildi.')
    return redirect('applications:my_applications')
