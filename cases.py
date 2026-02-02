from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory incident case storage
CASES = []


class CaseRequest(BaseModel):
    title: str
    severity: str
    description: str


@app.post("/case")
def create_case(req: CaseRequest):
    case = {
        "id": len(CASES) + 1,
        "title": req.title,
        "severity": req.severity,
        "description": req.description,
    }
    CASES.append(case)
    return {"message": "Case created", "case": case}


@app.get("/cases")
def list_cases():
    return {"cases": CASES}
