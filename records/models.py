from django.db import models
from django.conf import settings

class MedicalDocument(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=180)
    doc_type = models.CharField(max_length=40)  # "lab"|"rx"|"report"|...
    s3_key = models.CharField(max_length=512)
    mime = models.CharField(max_length=120)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    tags = models.JSONField(default=list, blank=True)
    hash = models.CharField(max_length=128, blank=True)

class Vital(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    kind = models.CharField(max_length=20)  # "bp","hr","spo2","temp","weight","glucose"
    value = models.FloatField(null=True, blank=True)
    # optional structured values:
    systolic = models.IntegerField(null=True, blank=True)
    diastolic = models.IntegerField(null=True, blank=True)
    unit = models.CharField(max_length=10, default="")
    measured_at = models.DateTimeField()

class LabResult(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=120)   # "HbA1c"
    value = models.FloatField()
    unit = models.CharField(max_length=20)
    ref_low = models.FloatField(null=True, blank=True)
    ref_high = models.FloatField(null=True, blank=True)
    taken_at = models.DateTimeField()
    lab_name = models.CharField(max_length=120, blank=True)
