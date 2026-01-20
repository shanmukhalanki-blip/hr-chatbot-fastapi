from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas import ChatRequest, ChatResponse
from app.db.database import SessionLocal
from app.db.crud import get_employee_by_emp_id, apply_leave
from app.core.date_parser import extract_dates

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    employee = get_employee_by_emp_id(db, request.employee_id)

    if not employee:
        return ChatResponse(reply="Employee not found.")

    message = request.message.lower()

    if "apply leave" in message:
        start_date, end_date = extract_dates(message)

        if not start_date or not end_date:
            reply = "Please use format: Apply leave from YYYY-MM-DD to YYYY-MM-DD"
        else:
            days, status = apply_leave(db, employee, start_date, end_date)
            if not days:
                reply = status
            else:
                reply = (
    f"Your leave request from {start_date} to {end_date} "
    f"for {days} days has been submitted for approval."
)


    elif "leave" in message:
        reply = f"You have {employee.leave_balance} leave days remaining."

    elif "manager" in message:
        reply = f"Your manager is {employee.manager}."

    elif "department" in message:
        reply = f"You work in the {employee.department} department."

    else:
        reply = "I can help with leave balance, leave application, manager info, or department details."

    return ChatResponse(reply=reply)
