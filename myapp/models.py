
from django.db import models

# Department Model
class Department(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=200)

    def __str__(self):
        return self.name



# Doctor Model
class Doctor(models.Model):
    firstname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50)
    qualification = models.CharField(max_length=50)
    specialization = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    timing = models.CharField(max_length=50)
    phonenumber = models.CharField(max_length=50)

    def __str__(self):
        return self.firstname


# Staff Model
class Staff(models.Model):
    firstname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50)
    qualification = models.CharField(max_length=50)
    specialization = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    address = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=50)

    def __str__(self):
        return self.firstname


# Service Model
class Service(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=200)

    def __str__(self):
        return self.name


# Appointment Model
class Appointment(models.Model):
    patientname = models.CharField(max_length=50)
    doctorname = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    appointment_date = models.DateField()
    time_slot = models.TimeField()
    token_number=models.IntegerField(unique=True)
    phonenumber = models.IntegerField()
    email = models.CharField(max_length=50)
    appointment_status = models.CharField(max_length=30, default="Not Confirm")

    def __str__(self):
        return self.patientname


# Contact Model
class Contact(models.Model):
    name = models.CharField(max_length=50)
    Email = models.CharField(max_length=50)
    subject = models.CharField(max_length=50)
    Message = models.CharField(max_length=200)

    def __str__(self):
        return self.name
