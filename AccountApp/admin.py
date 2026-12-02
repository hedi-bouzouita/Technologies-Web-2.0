from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Specialty, User


# =========================
# DOCTOR ADMIN
# =========================

@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'first_name',
        'last_name',
        'license_number',
        'phone',
    )

    list_filter = ('specialties',)

    search_fields = (
        'first_name',
        'last_name',
        'license_number',
    )

    list_per_page = 2

    ordering = ('last_name',)


# =========================
# PATIENT ADMIN
# =========================

@admin.register(Patient)
class PatientAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'first_name',
        'last_name',
        'national_id',
        'phone',
        'birth_date',
    )

    list_filter = ('birth_date',)

    search_fields = (
        'first_name',
        'last_name',
        'national_id',
    )

    list_per_page = 2

    ordering = ('last_name',)


# =========================
# SPECIALTY ADMIN
# =========================

@admin.register(Specialty)
class SpecialtyAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
    )

    search_fields = ('name',)

    list_per_page = 2

    ordering = ('name',)


# =========================
# USER ADMIN
# =========================

admin.site.register(User, UserAdmin)