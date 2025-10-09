# 🎼 SwaraManjari Notator — Manipal Hackathon 2025

> Convert Indian classical music audio files to Sa Re Ga Ma notation using Machine Learning and FastAPI, all in one folder!

---

## 📁 Folder Structure (after installing this must be the structure in VS Code folder)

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


---

## 🚀 How to Set Up & Run (VS Code or Terminal)

### 1. Clone/download the repo and organize your files as above.

### 2. Open your project folder in VS Code.

### 3. Create and activate a Python virtual environment (recommended):
NOTE: this file can only be run in Python 3.13.8 and lower 
Install python from https://www.python.org/downloads/release/python-3138/
```
python -m venv saregama_env

Windows:
saregama_env\Scripts\activate

Mac/Linux:
source saregama_env/bin/activate
```

### 4. Install dependencies:

```
pip install fastapi "uvicorn[standard]" joblib librosa numpy jupyter scikit-learn pandas matplotlib
```


### 5. **Running the App (for predictions and UI):**

```
uvicorn myapp:app --reload --port 5000
```

- 🌐 **Open** `http://127.0.0.1:5000` in your browser.
- **Upload** a `.wav` OR `.mp3` music file and see your Sa Re Ga Ma notation!

### 6. **Retrain the ML model (optional):**
- Open `SwaraManjari.ipynb` in VS Code/Jupyter.
- Save the new model as `model_rf.joblib` (overwrite existing).

---

## 📝 File Descriptions

- **data/**: Folders of audio training data for each note (Swar).
- **static/styles.css**: Styling for web UI.
- **index.html**: Web upload and prediction frontend.
- **model_rf.joblib**: Trained machine learning model file.
- **myapp.py**: FastAPI backend, serves UI and processes predictions.
- **SwaraManjari.ipynb**: Jupyter notebook for training/retraining.
- **saregama_dataset.csv**: CSV dataset for ML.

---

## 🛠️ Troubleshooting

- UI issues? Make sure `<link rel="stylesheet" href="/static/styles.css">` is in `index.html`.
- Upload fails? Check file type/size; use `.wav` files.
- Model errors? Retrain with `SwaraManjari.ipynb` and save as `model_rf.joblib`.

---

## 👥 Credits

Built for Manipal Hackathon 2025  
Developed by Team Harmony

---



