from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.db.crud import approve_leave, reject_leave

router = APIRouter(prefix="/manager", tags=["Manager"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/approve/{leave_id}")
def approve_leave_api(leave_id: int, db: Session = Depends(get_db)):
    message = approve_leave(db, leave_id)
    return {"status": message}


@router.post("/reject/{leave_id}")
def reject_leave_api(leave_id: int, db: Session = Depends(get_db)):
    message = reject_leave(db, leave_id)
    return {"status": message}
