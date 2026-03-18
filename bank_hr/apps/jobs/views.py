from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import JobPosting, Department


def job_list(request):
    postings = JobPosting.objects.filter(status=JobPosting.STATUS_ACTIVE).select_related('department')

    # Filtering
    query = request.GET.get('q', '')
    department_id = request.GET.get('department', '')
    experience = request.GET.get('experience', '')
    emp_type = request.GET.get('type', '')

    if query:
        postings = postings.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(department__name__icontains=query)
        )
    if department_id:
        postings = postings.filter(department_id=department_id)
    if experience:
        postings = postings.filter(experience_required=experience)
    if emp_type:
        postings = postings.filter(employment_type=emp_type)

    departments = Department.objects.all()
    context = {
        'postings': postings,
        'departments': departments,
        'query': query,
        'selected_department': department_id,
        'selected_experience': experience,
        'selected_type': emp_type,
        'experience_choices': JobPosting.EXPERIENCE_CHOICES,
        'type_choices': JobPosting.TYPE_CHOICES,
        'total_count': postings.count(),
    }
    return render(request, 'jobs/list.html', context)


def job_detail(request, pk):
    posting = get_object_or_404(JobPosting, pk=pk, status=JobPosting.STATUS_ACTIVE)
    user_applied = False
    if request.user.is_authenticated:
        user_applied = posting.applications.filter(applicant=request.user).exists()
    return render(request, 'jobs/detail.html', {'posting': posting, 'user_applied': user_applied})
