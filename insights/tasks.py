from celery import shared_task
from django.contrib.auth import get_user_model
from .analyzer import analyze_user
from notifications.push import push_recommendation

@shared_task
def analyze_all_users():
    User = get_user_model()
    for u in User.objects.filter(role="patient"):
        run = analyze_user(u)
        if run.risk_level in ("mod","high"):
            push_recommendation(u, run.summary)
