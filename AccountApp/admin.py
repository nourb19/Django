from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline
from .models import Doctor, Patient, Specialty, User


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


class DoctorPersoClass(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "license_number", "phone")
    list_filter = ("specialties",)
    search_fields = ("license_number", "last_name", "first_name")
    ordering = ("last_name",)
    inlines = [AppointmentInline]
    fieldsets = (
        ("Compte", {"fields": ("username", "password", "first_name", "last_name", "email")}),
        ("Médecin", {"fields": ("license_number", "phone", "specialties")}),
    )

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


class PatientPersoClass(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "national_id", "phone", "birth_date")
    search_fields = ("last_name", "first_name", "national_id")
    ordering = ("last_name",)
    inlines = [AppointmentInline]
    fieldsets = (
        ("Compte", {"fields": ("username", "password", "first_name", "last_name", "email")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient, PatientPersoClass)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {"fields": ("first_name", "last_name", "email")}),
    )