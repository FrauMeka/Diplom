
from pathlib import Path
from datetime import datetime
from time import perf_counter

import joblib

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request

from rules import check_rules

ROOT = Path(__file__).resolve().parents[1]

app = FastAPI(title="MekaWAF")

templates = Jinja2Templates(
    directory=str(ROOT / "src" / "templates")
)

# Load trained model
model = joblib.load(ROOT / "models" / "svm.joblib")

history = []


@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "result": None,
            "history": history
        }
    )


@app.post("/search", response_class=HTMLResponse)
def search(
    request: Request,
    payload: str = Form(...),
    mode: str = Form(...)
):

    if mode not in ["rules", "ml", "hybrid"]:
        return HTMLResponse("Invalid mode", status_code=400)

    if not payload.strip() or len(payload) > 2000:
        return HTMLResponse("Invalid input", status_code=400)

    start = perf_counter()

    rule_result = "Not used"
    ml_result = "Not used"

    # Run selected detection methods
    if mode in ["rules", "hybrid"]:
        rule_result = check_rules(payload)

    if mode in ["ml", "hybrid"]:
        ml_result = model.predict([payload])[0]

    # Block if an active detector identifies an attack
    blocked = (
        rule_result in ["SQLi", "XSS"]
        or ml_result in ["SQLi", "XSS"]
    )

    if blocked:
        decision = "BLOCK"
        status_code = 403
        message = "Request blocked."
    else:
        decision = "ALLOW"
        status_code = 200
        message = "Search request accepted."

    elapsed = (perf_counter() - start) * 1000

    result = {
        "time": datetime.now().strftime("%H:%M:%S"),
        "mode": mode,
        "rules": rule_result,
        "ml": ml_result,
        "decision": decision,
        "status": status_code,
        "message": message,
        "latency": round(elapsed, 3)
    }

    # Keep the latest 20 events
    history.insert(0, result)
    del history[20:]

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "result": result,
            "history": history
        },
        status_code=status_code
    )
