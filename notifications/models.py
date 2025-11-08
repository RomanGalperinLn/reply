from django.db import models
from django.conf import settings

class PushDevice(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    expo_token = models.CharField(max_length=300, unique=True)
    platform = models.CharField(max_length=10)  # ios|android
    active = models.BooleanField(default=True)
