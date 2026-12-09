from fastapi import FastAPI,UploadFile, File

app = FastAPI()

@app.post("/documents/")
async def create_upload_file(file: UploadFile = File(...)):
    return {"filename": file.filename}