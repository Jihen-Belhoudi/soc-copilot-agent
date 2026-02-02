# SOC Copilot Agent — MCP-Native AI Security Assistant

A local-first **Security Operations Copilot Agent** built with:

- **LLM orchestration**
- **Model Context Protocol (MCP) tools**
- **Role-Based Access Control (RBAC)**
- **Evidence-grounded SOC triage**

This project demonstrates how to build an enterprise-grade AI agent that connects securely to internal SOC tools such as alerts, authentication logs, and incident case management.

---

##  Key Features

Agentic SOC reasoning (triage + next actions)  
Fully local LLM inference via **Ollama**  
Tool integration using **Model Context Protocol (MCP)**  
MCP-native tools:

- `get_alert(alert_id)`
- `get_logs(username)`
- `create_case(title, severity, description)`

RBAC enforcement (`viewer`, `analyst`, `responder`, `admin`)  
Audit logging for all tool calls  
Clean evidence formatting (no hallucinated context)

---

## Architecture

User Prompt
│
▼
SOC Copilot Agent (FastAPI)
│
├── MCP Tool: Alerts Server
│
├── MCP Tool: Logs Server
│
└── MCP Tool: Cases Server
│
▼
LLM Response (Ollama)


---

## Tech Stack

| Component | Tool |
|----------|------|
| Language | Python 3.10+ |
| API Framework | FastAPI |
| LLM Runtime | Ollama (TinyLlama/Mistral) |
| Tool Protocol | MCP (Model Context Protocol) |
| Security | RBAC + Audit Logs |
| Agent Pattern | Tool-augmented reasoning |

---

## Installation

### 1. Clone Repository

```bash
git clone 
cd soc-copilot-agent

2. Create Virtual Environment

python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\Activate.ps1  # Windows

3. Install Dependencies

pip install -r requirements.txt

Run Ollama Locally

Install Ollama: https://ollama.com

Pull a model:
ollama pull tinyllama
Run Ollama server:

ollama serve
Run SOC Copilot Agent
Start FastAPI:

uvicorn main:app --reload --port 8000
Open Swagger UI:

http://127.0.0.1:8000/docs
Example Prompt
{
  "prompt": "Triage alert A-102. Is this an account compromise?",
  "role": "analyst"
}
Example Output
Suspicious login from Russia

Password change after login

High likelihood of account takeover

Recommended containment actions

MCP Tool Servers
Alerts MCP Server
python mcp_alerts.py
Logs MCP Server
python mcp_logs.py
Cases MCP Server
python mcp_cases.py