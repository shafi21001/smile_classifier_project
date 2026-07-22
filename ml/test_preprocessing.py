import cv2
import numpy as np
import os

def preprocess_image(image_path, target_size=(64, 64)):
    """
    Reads an image, converts it to grayscale, resizes it, 
    and flattens it into a 1D array.
    """
    # 1. Read image from disk
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not read image at {image_path}")

    # 2. Convert to Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. Resize to fixed target size (64x64)
    resized = cv2.resize(gray, target_size)

    # 4. Normalize pixel values to 0.0 - 1.0 (helps ML model converge better)
    normalized = resized / 255.0

    # 5. Flatten 2D array (64, 64) -> 1D array (4096,)
    flattened = normalized.flatten()

    return flattened

# --- Quick Test ---
if __name__ == "__main__":
    print("Testing image preprocessing routine...")
    # Find the first available image in your raw dataset
    smiling_folder = "data/raw/smiling"
    files = os.listdir(smiling_folder) if os.path.exists(smiling_folder) else []
    
    if files:
        sample_path = os.path.join(smiling_folder, files[0])
        features = preprocess_image(sample_path)
        
        print(f"Sample image: {sample_path}")
        print(f"Extracted feature vector shape: {features.shape}")
        print(f"First 10 pixel feature values: {features[:10]}")
    else:
        print("Please place extracted Kaggle images inside 'data/raw/smiling' and 'data/raw/non_smiling' first!")