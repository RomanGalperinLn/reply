import requests, json, os

def push_recommendation(user, message):
    tokens = list(user.pushdevice_set.filter(active=True).values_list("expo_token", flat=True))
    if not tokens: return
    payload = [{"to": t, "sound": "default", "title": "UzHealth recommendation", "body": message} for t in tokens]
    requests.post("https://exp.host/--/api/v2/push/send", json=payload, timeout=10)
