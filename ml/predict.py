import os
import pickle
import cv2
import numpy as np

MODEL_PATH = "ml/model.pkl"
IMAGE_SIZE = (64, 64)

LABEL_MAP = {
    1: "Smiling",
    0: "Not Smiling"
}

def load_model(model_path=MODEL_PATH):
    """
    Loads the trained pickle model from disk.
    """
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found at '{model_path}'. Please run training first.")
    
    with open(model_path, "rb") as f:
        model = pickle.load(f)
    return model

def predict_smile(image_path, model=None):
    """
    Takes an image path, preprocesses it, and returns the classification result.
    
    Returns:
        tuple: (label_str, confidence_percentage)
    """
    if model is None:
        model = load_model()

    # Preprocess image
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not load image at path: {image_path}")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, IMAGE_SIZE)
    normalized = resized / 255.0
    features = normalized.flatten().reshape(1, -1)  # Reshape for single sample prediction

    # Run Prediction
    prediction = model.predict(features)[0]
    
    # Get Probability / Confidence score
    probabilities = model.predict_proba(features)[0]
    confidence = probabilities[prediction] * 100

    predicted_label = LABEL_MAP.get(prediction, "Unknown")
    
    return predicted_label, confidence

# --- Quick Test ---
if __name__ == "__main__":
    print("Testing Inference Engine...")
    test_folder = "data/raw/smiling"
    if os.path.exists(test_folder) and os.listdir(test_folder):
        sample_img = os.path.join(test_folder, os.listdir(test_folder)[0])
        label, conf = predict_smile(sample_img)
        print(f"Image: {sample_img}")
        print(f"Result: {label} ({conf:.2f}% confidence)")
    else:
        print("Please train the model first using 'python ml/train.py'")