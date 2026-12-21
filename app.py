import os, json, time, secrets
from fastapi import FastAPI, Request, Header, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

APP_TOKEN = os.getenv("BRIDGE_TOKEN", "")
DATA_FILE = "/tmp/mt5_latest.json"
app = FastAPI(title="MT5 AI Bridge")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/mt5")
async def receive_mt5(payload: dict, authorization: str = Header(default="")):
    if not APP_TOKEN or authorization != f"Bearer {APP_TOKEN}":
        raise HTTPException(status_code=401, detail="Invalid bridge token")
    payload["_received_at"] = int(time.time())
    with open(DATA_FILE, "w") as f:
        json.dump(payload, f)
    return {"ok": True}

@app.get("/api/status")
async def status():
    try:
        with open(DATA_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return JSONResponse({"connected": False, "message": "Waiting for the MT5 desktop bridge"})
