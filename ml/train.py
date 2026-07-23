import os
import glob
import pickle
import cv2
import numpy as np
import gc
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import classification_report, accuracy_score

DATA_DIR = "data/raw"
MODEL_SAVE_PATH = "ml/model.pkl"
IMAGE_SIZE = (64, 64)

def extract_features(image_path, target_size=IMAGE_SIZE):
    img = cv2.imread(image_path)
    if img is None:
        return None
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, target_size)
    normalized = resized / 255.0
    return normalized.flatten()

def load_dataset():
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
            if not path.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.webp')):
                continue
                
            features = extract_features(path)
            if features is not None:
                X.append(features)
                y.append(label)
                count += 1
                
                # Progress logger for large datasets (every 1,000 images)
                if count % 1000 == 0:
                    print(f" - [{category}] Processed {count} images...")
        
        print(f"Loaded total {count} images for category '{category}'")

    return np.array(X, dtype=np.float32), np.array(y, dtype=np.int32)

def train_model():
    X, y = load_dataset()

    if len(X) == 0:
        print("Error: No images found in dataset folders!")
        return

    print(f"\nTotal Dataset Size: {X.shape[0]} samples with {X.shape[1]} features each.")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("\nTraining Support Vector Classifier (SVC)...")
    model = SVC(kernel='rbf', C=1.0, probability=True, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    print("\n" + "="*50)
    print(f" Model Accuracy: {acc * 100:.2f}%")
    print("="*50)

    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)

    with open(MODEL_SAVE_PATH, "wb") as f:
        pickle.dump(model, f)

    print(f"Model successfully saved to '{MODEL_SAVE_PATH}'")
    
    # Trigger garbage collection to clear training memory
    gc.collect()

if __name__ == "__main__":
    train_model()