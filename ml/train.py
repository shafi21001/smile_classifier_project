import os
import glob
import pickle
import cv2
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import classification_report, accuracy_score

# --- Configuration Constants ---
DATA_DIR = "data/raw"
MODEL_SAVE_PATH = "ml/model.pkl"
IMAGE_SIZE = (64, 64)

def extract_features(image_path, target_size=IMAGE_SIZE):
    """
    Loads an image, converts to grayscale, resizes, normalizes,
    and returns a 1D feature array.
    """
    img = cv2.imread(image_path)
    if img is None:
        return None
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, target_size)
    normalized = resized / 255.0
    return normalized.flatten()

def load_dataset():
    """
    Loads all images from raw folders and creates feature matrix X and label vector y.
    Labels:
      1 -> smiling
      0 -> non_smiling
    """
    X = []
    y = []

    categories = {
        "smiling": 1,
        "non_smiling": 0
    }

    print("Loading images and extracting features...")

    for category, label in categories.items():
        folder_path = os.path.join(DATA_DIR, category)
        image_paths = glob.glob(os.path.join(folder_path, "*.*"))
        
        count = 0
        for path in image_paths:
            # Filter non-image extensions if any
            if not path.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.webp')):
                continue
                
            features = extract_features(path)
            if features is not None:
                X.append(features)
                y.append(label)
                count += 1
        
        print(f"Loaded {count} images for category '{category}'")

    return np.array(X), np.array(y)

def train_model():
    """
    Main training function.
    """
    X, y = load_dataset()

    if len(X) == 0:
        print("Error: No images found in dataset folders! Check data/raw structure.")
        return

    print(f"\nTotal Dataset Size: {X.shape[0]} samples with {X.shape[1]} features each.")

    # Train-test split (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("\nTraining Support Vector Classifier (SVC)...")
    # probability=True allows predict_proba for confidence scores
    model = SVC(kernel='rbf', C=1.0, probability=True, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate model
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    print("\n" + "="*50)
    print(f" Model Accuracy: {acc * 100:.2f}%")
    print("="*50)
    print("\nDetailed Classification Report:")
    print(classification_report(y_test, y_pred, target_names=["Not Smiling", "Smiling"]))

    # Ensure output directory exists
    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)

    # Save model using pickle
    with open(MODEL_SAVE_PATH, "wb") as f:
        pickle.dump(model, f)

    print(f"Model successfully saved to '{MODEL_SAVE_PATH}'")

if __name__ == "__main__":
    train_model()