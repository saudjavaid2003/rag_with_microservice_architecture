from fastapi import FastAPI, UploadFile, File
from uuid import uuid4
from .utils.file import save_to_disk

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    id = uuid4()
    file_path = f"/mnt/uploads/{id}/{file.filename}"
    await save_to_disk(await file.read(), path=file_path)
    return {"id": str(id)}
