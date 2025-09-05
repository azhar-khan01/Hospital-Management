from django.contrib import admin
from .models import *

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'description']
    search_fields = ['name']

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['id', 'firstname', 'lastname', 'specialization', 'department', 'phonenumber']
    search_fields = ['firstname', 'lastname', 'specialization']
    list_filter = ['department']

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['id', 'firstname', 'lastname', 'specialization', 'department', 'phone_number']
    search_fields = ['firstname', 'lastname']
    list_filter = ['department']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'description']
    search_fields = ['name']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'patientname', 'doctorname', 'appointment_date', 'time_slot', 'token_number', 'appointment_status']
    search_fields = ['patientname', 'doctorname__firstname']
    list_filter = ['appointment_date', 'appointment_status']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'Email', 'subject']
    search_fields = ['name', 'subject']
