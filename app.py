import re, tempfile, uuid
from pathlib import Path
from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.background import BackgroundTask
from generator import generate_docx

BASE = Path(__file__).parent
OUT = BASE / "generated"
OUT.mkdir(exist_ok=True)
app = FastAPI(title="ARCADE PROJECT GENERATOR")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE / "static" / "index.html").read_text(encoding="utf-8")

def safe_name(value: str) -> str:
    value = value.strip()
    if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]{0,39}", value):
        raise HTTPException(status_code=422, detail="Use 1–40 letters; spaces, apostrophes, dots and hyphens are allowed.")
    return value

@app.post("/generate")
def generate(first_name: str = Form(...), last_name: str = Form(...)):
    first = safe_name(first_name)
    last = safe_name(last_name)
    path = OUT / f"{uuid.uuid4().hex}.docx"
    try:
        generate_docx(first, last, path)
    except Exception:
        path.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail="The project could not be generated. Please try again.")
    filename = f"{first}_{last}_Python_SQL_Project.docx"
    return FileResponse(
        path, media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename=filename, background=BackgroundTask(lambda: path.unlink(missing_ok=True))
    )
