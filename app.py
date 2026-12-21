import json
import os
import time
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

APP_TOKEN = os.getenv("BRIDGE_TOKEN", "")
DATA_FILE = Path("/tmp/mt5_latest.json")
Path("static").mkdir(exist_ok=True)
Path("templates").mkdir(exist_ok=True)

app = FastAPI(title="MT5 AI Bridge")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


def require_token(authorization: str) -> None:
    if not APP_TOKEN or authorization != f"Bearer {APP_TOKEN}":
        raise HTTPException(status_code=401, detail="Invalid bridge token")


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/health")
async def health():
    return {"ok": True, "service": "mt5-ai-bridge"}


@app.post("/api/mt5")
async def receive_mt5(payload: dict, authorization: str = Header(default="")):
    require_token(authorization)
    payload["_received_at"] = int(time.time())
    DATA_FILE.write_text(json.dumps(payload), encoding="utf-8")
    return {"ok": True}


@app.get("/api/status")
async def status(authorization: str = Header(default="")):
    require_token(authorization)
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return JSONResponse({"connected": False, "message": "Waiting for the MT5 desktop bridge"})
