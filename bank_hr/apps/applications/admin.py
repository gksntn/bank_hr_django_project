from django.contrib import admin
from .models import Application, ApplicationNote


class ApplicationNoteInline(admin.TabularInline):
    model = ApplicationNote
    extra = 1
    readonly_fields = ('created_at',)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('applicant', 'job', 'status', 'rating', 'assigned_to', 'created_at')
    list_filter = ('status', 'job__department', 'rating')
    search_fields = ('applicant__first_name', 'applicant__last_name', 'job__title')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [ApplicationNoteInline]

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('applicant', 'job', 'assigned_to')
