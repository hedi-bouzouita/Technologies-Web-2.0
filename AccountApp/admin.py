
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Specialty, Doctor, Patient


admin.site.register(Specialty)
admin.site.register(User, UserAdmin)


class DoctorAdmin(admin.ModelAdmin):

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ("license_number",)
        return ()


class PatientAdmin(admin.ModelAdmin):

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ("national_id",)
        return ()


admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Patient, PatientAdmin)
