from datetime import timedelta

from django.contrib import admin
from django.contrib import messages
from django.utils import timezone

from .models import Appointment


@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirm_appointments(model_admin, request, queryset):
    updated = queryset.update(status=Appointment.Status.CONFIRMED)
    model_admin.message_user(
        request,
        f"Rendez-vous confirmés : {updated}.",
        level=messages.SUCCESS,
    )


@admin.action(description="Annuler les rendez-vous sélectionnés")
def cancel_appointments(model_admin, request, queryset):
    updated = queryset.update(status=Appointment.Status.CANCELLED)
    model_admin.message_user(
        request,
        f"Rendez-vous annulés : {updated}.",
        level=messages.SUCCESS,
    )


class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0


class DateRangeFilter(admin.SimpleListFilter):
    title = "date du rendez-vous"
    parameter_name = "date_range"

    def lookups(self, request, model_admin):
        return (
            ("today", "Aujourd'hui"),
            ("this_week", "Cette semaine"),
            ("upcoming", "À venir"),
        )

    def queryset(self, request, queryset):
        if self.value() == "today":
            return queryset.filter(appointment_date__date=timezone.localdate())
        if self.value() == "this_week":
            today = timezone.localdate()
            week_start = today - timedelta(days=today.weekday())
            next_week = week_start + timedelta(days=7)
            return queryset.filter(
                appointment_date__date__gte=week_start,
                appointment_date__date__lt=next_week,
            )
        if self.value() == "upcoming":
            return queryset.filter(appointment_date__gt=timezone.now())
        return queryset


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "appointment_date",
        "doctor",
        "patient",
        "duration_minutes",
        "status",
    )
    list_filter = ("status", "doctor", DateRangeFilter)
    list_editable = ("status",)
    search_fields = (
        "patient__last_name",
        "patient__national_id",
        "doctor__last_name",
        "doctor__license_number",
    )
    ordering = ("-appointment_date",)
    list_per_page = 2
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )
    actions = [confirm_appointments, cancel_appointments]