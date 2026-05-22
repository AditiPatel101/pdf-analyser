from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
import os
import uuid
from ..db.session import get_db
from ..models.core import Upload, User
from ..tasks.analysis import process_pdf
from jose import jwt
from ..core.auth import SECRET_KEY, ALGORITHM
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/uploads", tags=["uploads"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = int(payload.get("sub"))
    except Exception:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

@router.post("/")
async def upload_pdf(
    file: UploadFile = File(...),
    year: int = Form(None),
    subject: str = Form(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    upload_dir = "data/uploads"
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, f"{uuid.uuid4()}_{file.filename}")

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    new_upload = Upload(
        user_id=current_user.id,
        filename=file.filename,
        file_path=file_path,
        status="pending"
    )
    db.add(new_upload)
    db.commit()
    db.refresh(new_upload)

    # Trigger background task
    process_pdf.delay(new_upload.id, file_path, year, subject)

    return {"id": new_upload.id, "status": new_upload.status}

@router.get("/")
def get_uploads(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Upload).filter(Upload.user_id == current_user.id).all()

@router.get("/{upload_id}")
def get_upload_status(upload_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    upload = db.query(Upload).filter(Upload.id == upload_id, Upload.user_id == current_user.id).first()
    if not upload:
        raise HTTPException(status_code=404, detail="Upload not found")
    return {"id": upload.id, "status": upload.status}
