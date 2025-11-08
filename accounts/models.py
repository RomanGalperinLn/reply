from django.db import models
from django.contrib.auth.models import AbstractUser

from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (("patient", "Patient"), ("doctor", "Doctor"))
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="patient")


class PatientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="patient")
    dob = models.DateField(null=True, blank=True)
    sex_at_birth = models.CharField(max_length=16, null=True, blank=True)
    height_cm = models.FloatField(null=True, blank=True)
    chronic_conditions = models.JSONField(default=list, blank=True)

class DoctorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="doctor")
    specialty = models.CharField(max_length=120, blank=True)
    license_no = models.CharField(max_length=120, blank=True)

class AccessLink(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name="access_doctors")
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="access_patients")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("patient", "doctor")
