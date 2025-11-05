# Manipal Hackathon 2025: SwaraManjari Notator

> **Note:** This README describes how to set up and run the SwaraManjari Notator project that converts Indian classical music audio files to Sa Re Ga Ma notation using Machine Learning and FastAPI.

**Team Name:** Team Harmony

**Problem Statement:** Convert Indian Classical Music Audios to Sa Re Ga Ma Notation

***

## Introduction

SwaraManjari Notator bridges the gap between tradition and modern technology by converting soulful Indian folk and classical music into precise Sa Re Ga Ma notation. This AI-powered tool preserves India’s rich musical heritage by offering an accessible and automated notation conversion solution using machine learning and FastAPI, all integrated into a seamless frontend interface.

***

## Access & Live Demo

*(Link to deployed website or app if available; otherwise, indicate local deployment only)*

***

## Local Deployment Instructions

For a complete technical review and local setup, follow these instructions:

### Method 1: Using Python Virtual Environment (Recommended)

1. **Clone or download the repository and organize files as below:**
   ```
   SwaraManjari-Notator/
   ├── data/
   │   ├── Da/
   │   ├── Ga/
   │   ├── Ma/
   │   ├── Ni/
   │   ├── Pa/
   │   ├── Re/
   │   └── Sa/
   ├── static/
   │   └── styles.css
   ├── index.html
   ├── model_rf.joblib
   ├── myapp.py
   ├── SwaraManjari.ipynb
   ├── saregama_dataset.csv
   ```

2. **Open the project folder in VS Code or terminal.**

3. **Create and activate a Python virtual environment (Python 3.13.8 or lower required):**
   Install python from https://www.python.org/downloads/release/python-3138/
   ```
   python -m venv saregama_env
   ```
   - Windows:
     ```
     saregama_env\Scripts\activate
     ```
   - Mac/Linux:
     ```
     source saregama_env/bin/activate
     ```

5. **Install project dependencies:**
   ```
   pip install fastapi "uvicorn[standard]" joblib librosa numpy jupyter scikit-learn pandas matplotlib
   ```

6. **Run the FastAPI app:**
   ```
   uvicorn myapp:app --reload --port 5000
   ```
   - Open browser at `http://127.0.0.1:5000`
   - Upload `.wav` or `.mp3` files to get Sa Re Ga Ma notation.

7. **Optional: Retrain the machine learning model**
   - Run `SwaraManjari.ipynb` and save the model as `model_rf.joblib` to overwrite.

***

## Features

#### Web Application

* Upload Indian classical music `.wav` or `.mp3` audio files.
* AI-powered conversion to Sa Re Ga Ma notation.
* Interactive UI for uploading and viewing notation results.
* Retrain ML model using included notebook for improved accuracy.

***

## Tech Stack

* **Frontend:** HTML, CSS, JavaScript
* **Backend:** FastAPI (Python)
* **Machine Learning:** scikit-learn, librosa
* **Data:** Custom dataset of Indian classical music notes
* **Deployment:** Local server using Uvicorn

***

If you need assistance with deployment, retraining model, or frontend integration, feel free to ask!
# one
