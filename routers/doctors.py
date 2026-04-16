from schemas import DoctorBase, DoctorDisplay
from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from db.database import get_db
from db import db_doctor

from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse


templates = Jinja2Templates(directory="forms")

router = APIRouter(
    prefix='/doctor',
    tags=['doctor']
)


# ---------------- API ROUTES ---------------- #

# Create Doctor
@router.post('/create_doctor', response_model=DoctorDisplay)
def create_doctor(request: DoctorBase, db: Session = Depends(get_db)):
    return db_doctor.create_doctor(db, request)


# Find Doctor
@router.get("/find_doctor/{username}", response_model=DoctorDisplay)
def get_doctor(username: str, db: Session = Depends(get_db)):
    return db_doctor.get_doctor(db, username)


# Update Doctor
@router.put("/update_doctor/{email}")
def update_doctor(email: str, request: DoctorBase, db: Session = Depends(get_db)):
    return db_doctor.update_doctor(db, email, request)


# Delete Doctor
@router.delete("/delete_doctor")
def delete_doctor(email: str, db: Session = Depends(get_db)):
    return db_doctor.delete_doctor(db, email)


# ---------------- FORM ROUTES ---------------- #

# Create doctor form
@router.get("/create", response_class=HTMLResponse)
def create_doctor_page(request: Request):
    return templates.TemplateResponse("create_doctor.html", {"request": request})


# Find doctor form
@router.get("/find", response_class=HTMLResponse)
def find_doctor_page(request: Request):
    return templates.TemplateResponse("find_doctor.html", {"request": request})


# Update doctor form
@router.get("/update", response_class=HTMLResponse)
def update_doctor_page(request: Request):
    return templates.TemplateResponse("update_doctor.html", {"request": request})


# Delete doctor form
@router.get("/delete", response_class=HTMLResponse)
def delete_doctor_page(request: Request):
    return templates.TemplateResponse("delete_doctor.html", {"request": request})