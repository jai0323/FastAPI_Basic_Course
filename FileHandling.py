from fastapi import FastAPI, UploadFile, File, HTTPException
import os 
from fastapi.staticfiles import StaticFiles
import shutil

app = FastAPI()

# Step 1: Ensure upload folder existi
UPLOAD_DIR = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

#  STEP 2: Static file setup
# URL: http://localhost:8000/files/<FILE_NAME>
app.mount("/files", StaticFiles(directory=UPLOAD_DIR), name="files")

# STEP 3: Upload file endpoint
@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    filename = file.filename
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not filename:
        raise HTTPException(
            status_code = 400,
            detail = "No file selected for upload"
        )

    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        return {
            "message": "File uploaded successfully",
            "filename": filename,
            "file_url": f"http://localhost:8000/files/{filename}"
        }

# STEP 4: get file url api
@app.get("/files/{filename}")
def get_file_url(filename: str):
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    return {
        "filename": filename,
        "file_url": f"http://localhost:8000/files/{filename}"
    }