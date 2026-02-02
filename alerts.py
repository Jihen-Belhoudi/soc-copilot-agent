from fastapi import FastAPI

app = FastAPI()

# Mock SOC alerts database
ALERTS = {
    "A-102": {
        "type": "Suspicious Login",
        "user": "j.doe",
        "ip": "185.23.44.10",
        "location": "Russia",
        "time": "2026-02-01 10:20 UTC",
        "severity": "High",
    },
    "A-103": {
        "type": "Multiple Failed Logins",
        "user": "admin",
        "ip": "41.22.18.5",
        "location": "Tunisia",
        "time": "2026-02-01 09:10 UTC",
        "severity": "Medium",
    },
}

@app.get("/alert/{alert_id}")
def get_alert(alert_id: str):
    return ALERTS.get(alert_id, {"error": "Alert not found"})
