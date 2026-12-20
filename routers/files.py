from pathlib import Path
from uuid import uuid4
from fastapi.responses import FileResponse #for downloading and for showing the image and ther are also other things
from fastapi import APIRouter, UploadFile, File, HTTPException

router = APIRouter(prefix="/files", tags=["Files"])

UPLOAD_DIR = Path("app/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 5 * 1024 * 1024

ALLOWED_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp"
}


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400,detail="Only JPEG, PNG, and WebP images are allowed")

    file_id = uuid4().hex
    extension = Path(file.filename or "").suffix.lower()

    allowed_extensions = {".jpg", ".jpeg", ".png", ".webp"}

    if extension not in allowed_extensions:
        raise HTTPException(status_code=400,detail="Invalid file extension")

    file_path = UPLOAD_DIR / f"{file_id}{extension}"

    size = 0

    try:
        with file_path.open("wb") as buffer:

            while chunk := await file.read(1024 * 1024):

                size += len(chunk)

                if size > MAX_FILE_SIZE:
                    raise HTTPException(status_code=413,detail="File is too large")
                buffer.write(chunk)

    except Exception:
        file_path.unlink(missing_ok=True)
        raise

    finally:
        await file.close()

    return {"message": "File uploaded successfully","file_id": file_id,"filename": file_path.name,"size": size}
    
    

@router.get("/download/{filename}")
def download_file(filename: str):
    
    if Path(filename).name!=filename:
        raise HTTPException(status_code=400, detail="invalid file")
    
    file_path = UPLOAD_DIR/filename
    
    if not file_path.is_file():
        raise HTTPException(status_code=404, detail="file not found")
    
    return FileResponse(path=file_path,filename=filename,media_type="application/octet-stream")


@router.get("/allimages")
def download_file():
    images=[]
    for file_path in UPLOAD_DIR.iterdir():
        images.append({
                "filename": file_path.name,
                "size": file_path.stat().st_size,
                "url": f"/files/view/{file_path.name}",
                "download_url": f"/files/download/{file_path.name}",
            })
    
    return {"count": len(images), "images": images}

MEDIA_TYPES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp",
}

@router.get("/view/{filename}")
def view_image(filename: str):
    if Path(filename).name != filename:
        raise HTTPException(status_code=400, detail="Invalid filename")

    file_path = UPLOAD_DIR / filename
    media_type = MEDIA_TYPES.get(file_path.suffix.lower())

    if not file_path.is_file() or media_type is None:
        raise HTTPException(status_code=404, detail="File not found")

    return FileResponse(path=file_path, media_type=media_type)