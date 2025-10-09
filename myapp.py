from fastapi import FastAPI, File, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import joblib
import librosa
import numpy as np
import io

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
model = joblib.load("model_rf.joblib")

@app.get("/", response_class=FileResponse)
async def index():
    return FileResponse("index.html")

@app.post("/predict/")
async def predict(file: UploadFile = File(...)):
    # Read the uploaded audio file
    content = await file.read()

    # Use librosa to decode audio file from bytes
    try:
        y, sr = librosa.load(io.BytesIO(content), sr=None)
    except Exception as e:
        return {"notes": [], "error": str(e)}
    
    # Process audio in 1-second frames for note prediction
    frame_length = sr  # 1 second
    hop_length = sr    # No overlap, stride 1 second
    n_mfcc = 13

    # Extract MFCCs for each 1s frame
    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=n_mfcc, hop_length=hop_length, n_fft=frame_length)
    mfccs_per_frame = mfccs.T

    # If no frames, return empty result
    if mfccs_per_frame.shape[0] == 0:
        return {"notes": []}

    # Predict note for each frame
    predicted_notes = model.predict(mfccs_per_frame)
    notes_list = predicted_notes.tolist()
    return {"notes": notes_list}
