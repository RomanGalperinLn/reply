from django.db import models
from django.conf import settings

class InsightRun(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    run_at = models.DateTimeField(auto_now_add=True)
    risk_level = models.CharField(max_length=10)  # "low","mod","high"
    summary = models.TextField(blank=True)
    details = models.JSONField(default=dict)
    model_version = models.CharField(max_length=40, default="v0.1")

class Recommendation(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    reason = models.TextField()
    recommended_action = models.CharField(max_length=200)  # "See GP in 1–2 weeks"
    status = models.CharField(max_length=10, default="new")  # "new"|"viewed"|"dismissed"
