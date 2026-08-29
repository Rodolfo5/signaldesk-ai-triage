from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .triage import triage_message


class TriageRequest(BaseModel):
    message: str = Field(min_length=12, max_length=4000)


BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="SignalDesk API", version="1.0.0")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/api/triage")
def triage(payload: TriageRequest) -> dict:
    try:
        return triage_message(payload.message)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")

