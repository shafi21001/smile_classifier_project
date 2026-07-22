# Smile Classifier - Web Application & ML Pipeline

A full-stack, containerized Machine Learning web application built using **FastAPI**, **Scikit-Learn**, **SQLAlchemy ORM**, **PostgreSQL**, and **Docker**. 

The application classifies facial images into two categories: **Smiling** 😊 or **Not Smiling** 😐.

---

## 📌 Project Features & Menu Structure

The web application contains four primary navigation menus:

1. **Home (`/`):** Explains the training and inference pipeline, feature extraction strategy, framework selection, and algorithm choice.
2. **Train (`/train`):** Provides a multi-file image upload form to retrain the smile classifier. Images are converted to JPG, used to retrain `model.pkl`, and cleaned up automatically post-training.
3. **Classify (`/classify`):** Accepts a single facial image, converts it to JPG format, runs real-time ML inference, saves the classification record to PostgreSQL, and displays the outcome on a dedicated Result page.
4. **History (`/history`):** Displays a history table showing image thumbnails, predicted classes, confidence scores, and UTC timestamps retrieved from PostgreSQL via SQLAlchemy ORM.

---

## 🛠️ Technology Stack & Model Rationale

* **Framework:** FastAPI (Asynchronous Python Web Framework)
* **Machine Learning Library:** Scikit-Learn
* **Algorithm Chosen:** **Support Vector Classifier (SVC)** with Radial Basis Function (RBF) Kernel
  * *Why SVC?* Support Vector Machines excel in high-dimensional feature spaces where pixel counts ($64 \times 64 = 4,096$ features) are large relative to dataset size. SVM maximizes decision margins and yields lightweight serialized model binaries (`model.pkl`).
* **Computer Vision:** OpenCV (`cv2`) & Pillow (`PIL`)
  * *Image Processing Pipeline:* Images are loaded $\rightarrow$ converted to single-channel Grayscale $\rightarrow$ resized to standard $64 \times 64$ dimensions $\rightarrow$ normalized to $[0.0, 1.0]$ float range $\rightarrow$ flattened into a 1D vector of 4,096 features.
* **Database & ORM:** PostgreSQL & SQLAlchemy ORM
* **Containerization:** Docker & Docker Compose (Custom Bridge Network: `YSDTP_B5_AI_30231`)

---

## 🚀 How to Run the Application using Docker Compose

### Prerequisites
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.

### Execution Steps
1. Clone or open the project folder in your terminal.
2. Build and launch the multi-container stack:
   ```bash
   docker-compose up --build
3. Access the web application in your browser:
URL: http://localhost:8000
📊 Dataset & Model Retraining
Dataset Source: Kaggle (chazzer/smiling-or-not-face-data)
Classes: Binary (smiling vs. non_smiling)
Manual Local Retraining:
code
Bash
python ml/train.py
📡 Docker Network & Service Architecture
Docker Network Name: YSDTP_B5_AI_30231
Services:
db (PostgreSQL 15 Container running on internal port 5432)
web (FastAPI Web Application Container mapped to host port 8000)
Outside Access: Port mapping "8000:8000" allows full accessibility over local networks.
code
Code
---

# 4. Final Requirement Checklist Verification

Let's perform a final audit against all 21 original project specifications:

| # | Specification Requirement | Status |
| :-: | :--- | :-: |
| **1** | Kaggle Dataset (`chazzer/smiling-or-not-face-data`) downloaded | ✅ Completed |
| **2** | 2-class training script using Scikit-Learn | ✅ Completed (`ml/train.py`) |
| **3** | Save trained model in pickle file | ✅ Completed (`ml/model.pkl`) |
| **4** | Inference script using saved model | ✅ Completed (`ml/predict.py`) |
| **5** | FastAPI project named "Smile Classifier - 30231" | ✅ Completed (`app/main.py`) |
| **6** | Four menus: Home, Train, Classify, History | ✅ Completed (Jinja2 Navigation) |
| **7** | Home page explanation of pipeline, model selection & framework | ✅ Completed (`app/templates/home.html`) |
| **8** | Train page upload option with multiple image files | ✅ Completed (`app/templates/train.html`) |
| **9** | Classify page upload option for single image | ✅ Completed (`app/templates/classify.html`) |
| **10-11** | Image conversion to JPG format and saved to file system | ✅ Completed (`app/utils.py` - `save_as_jpg`) |
| **12** | Use uploaded files for training, save pickle, delete training images | ✅ Completed (`POST /train` handler) |
| **13** | Classify uploaded file, save in DB, show result in another page | ✅ Completed (`result.html` + `POST /classify`) |
| **14** | History page table showing Image, Class, and Date-Time | ✅ Completed (`app/templates/history.html`) |
| **15** | Connect database, save image path, class, datetime (PostgreSQL) | ✅ Completed (`app/models.py`) |
| **16** | Use SQLAlchemy ORM for database connections | ✅ Completed (`app/database.py`) |
| **17** | Prepare Docker network (`YSDTP_B5_AI_30231`) | ✅ Completed (`docker-compose.yml`) |
| **18** | Docker compose file for database using same network | ✅ Completed (`db` service) |
| **19** | Docker compose file for "Smile Classifier" using same network | ✅ Completed (`web` service) |
| **20** | Accessible for outside network (port mapping `8000:8000`) | ✅ Completed |
| **21** | Naming convention, clean coding, and documentation | ✅ Completed (`README.md` & PEP 8 audit) |

---