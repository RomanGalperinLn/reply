import numpy as np
from datetime import datetime, timedelta
from records.models import Vital, LabResult
from .models import InsightRun, Recommendation

def analyze_user(user):
    now = datetime.utcnow()
    vitals = Vital.objects.filter(owner=user, measured_at__gte=now - timedelta(days=90))
    labs = LabResult.objects.filter(owner=user, taken_at__gte=now - timedelta(days=365))

    risk = "low"
    reasons = []

    # Example rules
    # BP
    last_bp = vitals.filter(kind="bp").order_by("-measured_at").first()
    if last_bp and (last_bp.systolic and last_bp.diastolic):
        if last_bp.systolic >= 140 or last_bp.diastolic >= 90:
            risk = "mod"
            reasons.append(f"Elevated BP: {last_bp.systolic}/{last_bp.diastolic} mmHg.")

    # Heart rate trend
    hr = list(vitals.filter(kind="hr").values_list("value", flat=True))
    if len(hr) >= 5 and np.mean(hr[-5:]) > 95:
        risk = "mod"
        reasons.append("Consistently high resting heart rate trend.")

    # HbA1c
    hba1c = labs.filter(name__iexact="HbA1c").order_by("-taken_at").first()
    if hba1c and hba1c.value >= 6.5:
        risk = "high"
        reasons.append(f"HbA1c {hba1c.value}{hba1c.unit} suggests diabetes threshold.")

    summary = "; ".join(reasons) or "No concerning patterns found."
    run = InsightRun.objects.create(owner=user, risk_level=risk, summary=summary, details={"rules": reasons})

    if risk in ("mod", "high"):
        action = "Book a GP visit in 1–2 weeks" if risk=="mod" else "Book a GP visit within a few days"
        Recommendation.objects.create(owner=user, reason=summary, recommended_action=action)
    return run
