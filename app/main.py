import os
from typing import List
from fastapi import FastAPI, Request, Depends, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.models import ClassificationHistory
from app.utils import save_as_jpg, clear_directory_contents
from ml.train import train_model
from ml.predict import predict_smile

# Create DB tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smile Classifier - YourID")

# Ensure static uploads directory exists and mount static directory
os.makedirs("app/static/uploads", exist_ok=True)
app.mount("/app/static", StaticFiles(directory="app/static"), name="static")

# Initialize Jinja2 Templates
templates = Jinja2Templates(directory="app/templates")

# --- 1. Home Routes ---
@app.get("/")
def home_page(request: Request):
    return templates.TemplateResponse(request=request, name="home.html")

# --- 2. Train Routes ---
@app.get("/train")
def train_page(request: Request):
    return templates.TemplateResponse(request=request, name="train.html")

@app.post("/train")
def handle_train(
    request: Request,
    smiling_files: List[UploadFile] = File(...),
    non_smiling_files: List[UploadFile] = File(...)
):
    smiling_dir = "data/raw/smiling"
    non_smiling_dir = "data/raw/non_smiling"

    # Step 1: Save & Convert all uploaded images to JPG format in raw folders
    saved_smiling_count = 0
    for file in smiling_files:
        if file.filename:
            save_as_jpg(file, smiling_dir)
            saved_smiling_count += 1

    saved_non_smiling_count = 0
    for file in non_smiling_files:
        if file.filename:
            save_as_jpg(file, non_smiling_dir)
            saved_non_smiling_count += 1

    # Step 2: Trigger model retraining script
    train_model()

    # Step 3: Delete uploaded training images as specified in Requirement 12
    clear_directory_contents(smiling_dir)
    clear_directory_contents(non_smiling_dir)

    success_msg = f"Model retrained successfully! Processed {saved_smiling_count} smiling & {saved_non_smiling_count} non-smiling images. Training files have been cleaned up."
    
    return templates.TemplateResponse(
        request=request,
        name="train.html",
        context={"message": success_msg}
    )

# --- 3. Classify Routes ---
@app.get("/classify")
def classify_page(request: Request):
    return templates.TemplateResponse(request=request, name="classify.html")

@app.post("/classify")
def handle_classify(
    request: Request,
    image_file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    uploads_dir = "app/static/uploads"
    
    # Step 1: Save uploaded image as JPG in static file system (Requirements 10 & 11)
    saved_jpg_path = save_as_jpg(image_file, uploads_dir)

    # Step 2: Run ML Inference on saved image
    predicted_class, confidence = predict_smile(saved_jpg_path)

    # Step 3: Save result into Database (Requirements 13, 14 & 15)
    db_record = ClassificationHistory(
        image_path=saved_jpg_path,
        resultant_class=predicted_class,
        confidence=confidence
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)

    # Step 4: Render result page (Requirement 13)
    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "image_path": saved_jpg_path,
            "result_class": predicted_class,
            "confidence": confidence
        }
    )

# --- 4. History Routes ---
@app.get("/history")
def history_page(request: Request, db: Session = Depends(get_db)):
    history_records = db.query(ClassificationHistory).order_by(ClassificationHistory.created_at.desc()).all()
    return templates.TemplateResponse(
        request=request, 
        name="history.html", 
        context={"history": history_records}
    )