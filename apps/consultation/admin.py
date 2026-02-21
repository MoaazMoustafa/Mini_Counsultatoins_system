from django.contrib import admin

from apps.consultation.models import Consultation


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "created_at", "ai_summary")
    list_filter = ("patient",)
    search_fields = ("symptoms", "diagnosis")
