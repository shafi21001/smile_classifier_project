import os
import io
import uuid
import shutil
from PIL import Image

def save_as_jpg(upload_file, target_directory: str) -> str:
    """
    Reads an uploaded file, converts it to JPG format if necessary,
    and saves it to disk with a unique UUID filename.
    
    Returns:
        str: Relative file path where the JPG was saved.
    """
    os.makedirs(target_directory, exist_ok=True)
    
    # Generate unique filename: e.g. "3f2a1b9c.jpg"
    unique_filename = f"{uuid.uuid4().hex}.jpg"
    full_save_path = os.path.join(target_directory, unique_filename)

    # Read binary bytes from uploaded file
    image_bytes = upload_file.file.read()
    image = Image.open(io.BytesIO(image_bytes))

    # Convert modes like RGBA (transparent PNGs) or Palette images to RGB
    if image.mode in ("RGBA", "P", "LA", "CMYK"):
        image = image.convert("RGB")

    # Save as JPEG format
    image.save(full_save_path, "JPEG", quality=90)
    
    # Standardize path separators for web URLs (use forward slashes)
    return full_save_path.replace("\\", "/")

def clear_directory_contents(directory_path: str):
    """
    Deletes all files and subdirectories inside a given directory.
    (Used to fulfill Requirement 12: deleting uploaded images after training).
    """
    if os.path.exists(directory_path):
        for item in os.listdir(directory_path):
            item_path = os.path.join(directory_path, item)
            try:
                if os.path.isfile(item_path) or os.path.islink(item_path):
                    os.unlink(item_path)
                elif os.path.isdir(item_path):
                    shutil.rmtree(item_path)
            except Exception as e:
                print(f"Error deleting file {item_path}: {e}")