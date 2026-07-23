import os
import uuid
import shutil
from PIL import Image

def save_as_jpg(upload_file, target_directory: str) -> str:
    """
    Optimized for high-volume uploads (10,000+ files).
    Streams image directly to disk, converts to JPG, and closes file descriptors
    immediately to prevent memory leaks and OS file handle exhaustion.
    """
    os.makedirs(target_directory, exist_ok=True)
    
    unique_filename = f"{uuid.uuid4().hex}.jpg"
    full_save_path = os.path.join(target_directory, unique_filename)

    try:
        # Stream image directly from upload file handle
        with Image.open(upload_file.file) as image:
            if image.mode in ("RGBA", "P", "LA", "CMYK"):
                image = image.convert("RGB")
            # Quality 85 optimizes write speed and reduces disk space usage
            image.save(full_save_path, "JPEG", quality=85)
    finally:
        # CRITICAL FOR 10,000+ FILES: Close file stream handle immediately
        upload_file.file.close()

    return full_save_path.replace("\\", "/")

def clear_directory_contents(directory_path: str):
    """
    Deletes all temporary files in training directory post-training.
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