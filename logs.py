from fastapi import FastAPI

app = FastAPI()

# Mock authentication logs database
AUTH_LOGS = [
    {
        "user": "j.doe",
        "ip": "185.23.44.10",
        "location": "Russia",
        "event": "login_success",
        "time": "2026-02-01 10:20 UTC",
    },
    {
        "user": "j.doe",
        "ip": "185.23.44.10",
        "location": "Russia",
        "event": "password_change",
        "time": "2026-02-01 10:25 UTC",
    },
    {
        "user": "admin",
        "ip": "41.22.18.5",
        "location": "Tunisia",
        "event": "login_failed",
        "time": "2026-02-01 09:10 UTC",
    },
]


@app.get("/logs/{username}")
def get_logs(username: str):
    results = [log for log in AUTH_LOGS if log["user"] == username]

    if not results:
        return {"error": "No logs found"}

    return {"logs": results}
