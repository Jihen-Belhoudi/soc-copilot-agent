from fastapi import FastAPI, HTTPException
from mcp_tools import mcp_get_logs
from mcp_tools import mcp_create_case
from pydantic import BaseModel
import httpx
import re
import traceback

# ✅ MCP tool wrapper
from mcp_tools import mcp_get_alert

app = FastAPI()

# -----------------------------
# Ollama settings
# -----------------------------
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "tinyllama"

# -----------------------------
# REST Tool APIs (Logs + Cases)
# -----------------------------
LOGS_API = "http://127.0.0.1:8002/logs/"
CASES_API = "http://127.0.0.1:8003/case"

# -----------------------------
# RBAC Permissions
# -----------------------------
ROLE_PERMISSIONS = {
    "viewer": ["alerts"],
    "analyst": ["alerts", "logs"],
    "responder": ["alerts", "logs", "cases"],
    "admin": ["alerts", "logs", "cases"],
}

# -----------------------------
# Audit Logger (internal only)
# -----------------------------
def audit_log(role: str, tool: str, decision: str):
    print(f"[AUDIT] role={role} tool={tool} decision={decision}")


# -----------------------------
# Request schema
# -----------------------------
class ChatRequest(BaseModel):
    prompt: str
    role: str = "analyst"


# -----------------------------
# Health endpoint
# -----------------------------
@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL}


# -----------------------------
# Main Agent Endpoint
# -----------------------------
@app.post("/chat")
async def chat(req: ChatRequest):

    prompt = req.prompt
    role = req.role

    try:
        tool_context = ""

        # =============================
        # 1. MCP TOOL: Fetch Alert Data
        # =============================
        match = re.search(r"A-\d+", prompt)

        if match:
            alert_id = match.group()

            # RBAC check: Alerts
            if "alerts" not in ROLE_PERMISSIONS.get(role, []):
                audit_log(role, "alerts", "DENY")
                raise HTTPException(
                    status_code=403,
                    detail="Not allowed to access alerts"
                )

            audit_log(role, "alerts", "ALLOW")

            # ✅ MCP call returns dict
            alert_data = await mcp_get_alert(alert_id)

            tool_context += (
                "\n\n=== ALERT EVIDENCE ===\n"
                f"{alert_data}\n"
            )

            # Extract username safely
            username = alert_data.get("user")
            if not username:
                raise HTTPException(status_code=500, detail="Alert missing user field")

            # =============================
            # 2. REST TOOL: Fetch Logs
            # =============================
            if "logs" not in ROLE_PERMISSIONS.get(role, []):
                audit_log(role, "logs", "DENY")
                raise HTTPException(
                    status_code=403,
                    detail="Not allowed to access logs"
                )

            audit_log(role, "logs", "ALLOW")

         

            logs_data = await mcp_get_logs(username)


            tool_context += (
                "\n\n=== AUTHENTICATION LOGS ===\n"
                f"{logs_data}\n"
            )

            # =============================
            # 3. REST TOOL: Create Case
            #    (Responder/Admin only)
            # =============================
            if "cases" in ROLE_PERMISSIONS.get(role, []):
                audit_log(role, "cases", "ALLOW")

                case_payload = {
                    "title": f"Incident created from {alert_id}",
                    "severity": alert_data.get("severity", "High"),
                    "description": (
                        f"Auto-generated case for alert {alert_id}. "
                        f"Evidence: {logs_data}"
                    ),
                }

        
                
                case_result = await mcp_create_case(
                           title=f"Incident from {alert_id}",
                           severity=alert_data.get("severity", "High"),
                           description=f"Evidence: {logs_data}")

                # ✅ Only include if created
                tool_context += (
                    "\n\n=== INCIDENT CASE STATUS ===\n"
                    f"{case_result}\n"
                )

            else:
                audit_log(role, "cases", "DENY")
                # ✅ Do NOT leak RBAC/tool denial to LLM
                pass

        # =============================
        # 4. Send Evidence to Ollama
        # =============================
        payload = {
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are SOC Copilot.\n"
                        "You will receive structured evidence from tools.\n"
                        "Do NOT mention internal permissions, RBAC, or tool access decisions.\n"
                        "Only focus on security triage.\n\n"
                        "Output format:\n"
                        "1. Summary\n"
                        "2. Evidence\n"
                        "3. Risk Assessment\n"
                        "4. Recommended Actions\n"
                    ),
                },
                {
                    "role": "user",
                    "content": prompt + tool_context,
                },
            ],
            "stream": False,
        }

        timeout = httpx.Timeout(
            connect=10.0,
            read=300.0,
            write=10.0,
            pool=10.0,
        )

        async with httpx.AsyncClient(timeout=timeout) as client:
            r = await client.post(OLLAMA_URL, json=payload)
            r.raise_for_status()
            data = r.json()

        return {"answer": data["message"]["content"]}

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
