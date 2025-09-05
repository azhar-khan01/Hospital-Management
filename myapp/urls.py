from django.urls import path
from . import views

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [

    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # Department
    path('departments/', views.department_list, name='department-list'),
    path('departments/create/', views.department_create, name='department-create'),
    path('departments/<int:pk>/', views.department_detail, name='department-detail'),
    path('departments/<int:pk>/update/', views.department_update, name='department-update'),
    path('departments/<int:pk>/delete/', views.department_delete, name='department-delete'),

    # Doctor
    path('doctors/', views.doctor_list, name='doctor-list'),
    path('doctors/create/', views.doctor_create, name='doctor-create'),
    path('doctors/<int:pk>/', views.doctor_detail, name='doctor-detail'),
    path('doctors/<int:pk>/update/', views.doctor_update, name='doctor-update'),
    path('doctors/<int:pk>/delete/', views.doctor_delete, name='doctor-delete'),

    # Staff
    path('staff/', views.staff_list, name='staff-list'),
    path('staff/create/', views.staff_create, name='staff-create'),
    path('staff/<int:pk>/', views.staff_detail, name='staff-detail'),
    path('staff/<int:pk>/update/', views.staff_update, name='staff-update'),
    path('staff/<int:pk>/delete/', views.staff_delete, name='staff-delete'),

    # Service
    path('services/', views.service_list, name='service-list'),
    path('services/create/', views.service_create, name='service-create'),
    path('services/<int:pk>/', views.service_detail, name='service-detail'),
    path('services/<int:pk>/update/', views.service_update, name='service-update'),
    path('services/<int:pk>/delete/', views.service_delete, name='service-delete'),

    # Appointment
    path('appointments/', views.appointment_list, name='appointment-list'),
    path('appointments/create/', views.appointment_create, name='appointment-create'),
    path('appointments/<int:pk>/', views.appointment_detail, name='appointment-detail'),
    path('appointments/<int:pk>/update/', views.appointment_update, name='appointment-update'),
    path('appointments/<int:pk>/delete/', views.appointment_delete, name='appointment-delete'),

    # Contact
    path('contacts/', views.contact_list, name='contact-list'),
    path('contacts/create/', views.contact_create, name='contact-create'),
    path('contacts/<int:pk>/', views.contact_detail, name='contact-detail'),
    path('contacts/<int:pk>/delete/', views.contact_delete, name='contact-delete'),
]
