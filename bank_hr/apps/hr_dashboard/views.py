from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from django.core.paginator import Paginator
from apps.applications.models import Application, ApplicationNote
from apps.applications.forms import HRStatusUpdateForm, ApplicationNoteForm
from apps.jobs.models import JobPosting, Department
from apps.jobs.forms import JobPostingForm
from apps.accounts.models import User


def hr_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.is_hr_staff:
            messages.error(request, 'Bu sayfaya erişim yetkiniz yok.')
            return redirect('jobs:list')
        return view_func(request, *args, **kwargs)
    return wrapper


@hr_required
def dashboard(request):
    total_applications = Application.objects.count()
    pending = Application.objects.filter(status=Application.STATUS_PENDING).count()
    reviewing = Application.objects.filter(status=Application.STATUS_REVIEWING).count()
    interview = Application.objects.filter(status=Application.STATUS_INTERVIEW).count()
    active_jobs = JobPosting.objects.filter(status=JobPosting.STATUS_ACTIVE).count()

    recent_applications = Application.objects.select_related(
        'applicant', 'job', 'job__department'
    ).order_by('-created_at')[:8]

    by_department = Department.objects.annotate(
        app_count=Count('postings__applications')
    ).order_by('-app_count')[:5]

    by_status = Application.objects.values('status').annotate(count=Count('id'))

    context = {
        'total_applications': total_applications,
        'pending': pending,
        'reviewing': reviewing,
        'interview': interview,
        'active_jobs': active_jobs,
        'recent_applications': recent_applications,
        'by_department': by_department,
        'by_status': by_status,
    }
    return render(request, 'hr_dashboard/dashboard.html', context)


@hr_required
def application_list(request):
    applications = Application.objects.select_related(
        'applicant', 'job', 'job__department', 'assigned_to'
    ).order_by('-created_at')

    # Filters
    status_filter = request.GET.get('status', '')
    dept_filter = request.GET.get('department', '')
    query = request.GET.get('q', '')
    rating_filter = request.GET.get('rating', '')

    if status_filter:
        applications = applications.filter(status=status_filter)
    if dept_filter:
        applications = applications.filter(job__department_id=dept_filter)
    if query:
        applications = applications.filter(
            Q(applicant__first_name__icontains=query) |
            Q(applicant__last_name__icontains=query) |
            Q(job__title__icontains=query)
        )
    if rating_filter:
        applications = applications.filter(rating=rating_filter)

    paginator = Paginator(applications, 20)
    page = request.GET.get('page')
    applications_page = paginator.get_page(page)

    context = {
        'applications': applications_page,
        'departments': Department.objects.all(),
        'status_choices': Application.STATUS_CHOICES,
        'status_filter': status_filter,
        'dept_filter': dept_filter,
        'query': query,
        'rating_filter': rating_filter,
        'total': paginator.count,
    }
    return render(request, 'hr_dashboard/application_list.html', context)


@hr_required
def application_review(request, pk):
    application = get_object_or_404(
        Application.objects.select_related('applicant', 'job', 'assigned_to'),
        pk=pk
    )
    status_form = HRStatusUpdateForm(instance=application)
    note_form = ApplicationNoteForm()

    if request.method == 'POST':
        if 'update_status' in request.POST:
            status_form = HRStatusUpdateForm(request.POST, instance=application)
            if status_form.is_valid():
                status_form.save()
                messages.success(request, 'Başvuru güncellendi.')
                return redirect('hr_dashboard:application_review', pk=pk)
        elif 'add_note' in request.POST:
            note_form = ApplicationNoteForm(request.POST)
            if note_form.is_valid():
                note = note_form.save(commit=False)
                note.application = application
                note.author = request.user
                note.save()
                messages.success(request, 'Not eklendi.')
                return redirect('hr_dashboard:application_review', pk=pk)

    notes = application.notes.select_related('author').order_by('-created_at')
    context = {
        'application': application,
        'status_form': status_form,
        'note_form': note_form,
        'notes': notes,
    }
    return render(request, 'hr_dashboard/application_review.html', context)


@hr_required
def job_manage(request):
    jobs = JobPosting.objects.select_related('department', 'created_by').annotate(
        app_count=Count('applications')
    ).order_by('-created_at')
    return render(request, 'hr_dashboard/job_manage.html', {'jobs': jobs})


@hr_required
def job_create(request):
    if request.method == 'POST':
        form = JobPostingForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.created_by = request.user
            job.save()
            messages.success(request, f'"{job.title}" ilanı oluşturuldu.')
            return redirect('hr_dashboard:job_manage')
    else:
        form = JobPostingForm()
    return render(request, 'hr_dashboard/job_form.html', {'form': form, 'title': 'Yeni İlan Oluştur'})


@hr_required
def job_edit(request, pk):
    job = get_object_or_404(JobPosting, pk=pk)
    if request.method == 'POST':
        form = JobPostingForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'İlan güncellendi.')
            return redirect('hr_dashboard:job_manage')
    else:
        form = JobPostingForm(instance=job)
    return render(request, 'hr_dashboard/job_form.html', {'form': form, 'title': 'İlanı Düzenle', 'job': job})


@hr_required
def reports(request):
    status_data = Application.objects.values('status').annotate(count=Count('id'))
    dept_data = Department.objects.annotate(
        total=Count('postings__applications'),
        pending=Count('postings__applications', filter=Q(postings__applications__status='pending')),
        accepted=Count('postings__applications', filter=Q(postings__applications__status='accepted')),
    )
    top_candidates = Application.objects.filter(
        rating__isnull=False
    ).select_related('applicant', 'job').order_by('-rating', '-created_at')[:10]

    context = {
        'status_data': status_data,
        'dept_data': dept_data,
        'top_candidates': top_candidates,
        'total_applicants': User.objects.filter(role='applicant').count(),
        'total_jobs': JobPosting.objects.count(),
        'active_jobs': JobPosting.objects.filter(status='active').count(),
        'hired': Application.objects.filter(status='accepted').count(),
    }
    return render(request, 'hr_dashboard/reports.html', context)
