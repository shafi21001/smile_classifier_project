import os
from fastapi import FastAPI, Request, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.models import ClassificationHistory

# Create DB tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smile Classifier - YourID")

# Ensure static uploads directory exists and mount static directory
os.makedirs("app/static/uploads", exist_ok=True)
app.mount("/app/static", StaticFiles(directory="app/static"), name="static")

# Initialize Jinja2 Templates
templates = Jinja2Templates(directory="app/templates")

# --- 1. Home Menu Route ---
@app.get("/")
def home_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="home.html"
    )

# --- 2. Train Menu Route ---
@app.get("/train")
def train_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="train.html"
    )

# --- 3. Classify Menu Route ---
@app.get("/classify")
def classify_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="classify.html"
    )

# --- 4. History Menu Route ---
@app.get("/history")
def history_page(request: Request, db: Session = Depends(get_db)):
    # Retrieve all classification history records ordered by newest first
    history_records = db.query(ClassificationHistory).order_by(ClassificationHistory.created_at.desc()).all()
    return templates.TemplateResponse(
        request=request, 
        name="history.html", 
        context={"history": history_records}
    )