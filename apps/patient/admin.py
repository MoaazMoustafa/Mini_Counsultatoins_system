from django.contrib import admin

from apps.patient.models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "date_of_birth")
    search_fields = ("full_name", "email")
