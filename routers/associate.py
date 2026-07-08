from fastapi import APIRouter, Depends, Form, Request
from sqlalchemy.orm import Session
from db.database import get_db
from db.models import DbUser, DbDoctor
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from db import db_doctor
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from fastapi import HTTPException
from db.hash import Hash
from dotenv import load_dotenv
import os

load_dotenv()

username = os.getenv("EMAIL_USER")
password = os.getenv("EMAIL_PASSWORD")

router = APIRouter()

templates = Jinja2Templates(directory="templates")

conf = ConnectionConfig(
    MAIL_USERNAME=username, 
    MAIL_PASSWORD=password,
    MAIL_FROM=username,
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
)

@router.post("/associate")
async def associate_patient_doctor(
    aadhar_number: str = Form(...),
    doctor_id: int = Form(...),
    db: Session = Depends(get_db)
):
    users = db.query(DbUser).all()

    patient = None
    for user in users:
        if Hash.verify(user.aadhar_number, aadhar_number):
            patient = user
            break

    doctor = db.query(DbDoctor).filter(DbDoctor.id == doctor_id).first()

    if not patient or not doctor:
        raise HTTPException(status_code=404, detail="Patient or Doctor not found")

    if doctor not in patient.doctors:
        patient.doctors.append(doctor)
        db.commit()

    message = MessageSchema(
        subject="New Appointment Booked",
        recipients=[doctor.email],
        body=f"""
Dear Dr. {doctor.doctor_name},

A new appointment has been booked by {patient.username}.

Please check your dashboard.
""",
        subtype="plain"
    )

    fm = FastMail(conf)
    await fm.send_message(message)

    return RedirectResponse(
        url=f"/success?patient_name={patient.username}&doctor_name={doctor.doctor_name}",
        status_code=303
    )

templates2 = Jinja2Templates(directory="forms")
@router.get("/success", response_class=HTMLResponse)
def success_page(request: Request, patient_name: str, doctor_name: str):
    return templates2.TemplateResponse(
        "success.html",
        {
            "request": request,
            "patient_name": patient_name,
            "doctor_name": doctor_name
        }
    )
@router.get("/book", response_class=HTMLResponse)
def book_doctor_page(request: Request, db: Session = Depends(get_db)):
    doctors = db.query(DbDoctor).all()

    return templates2.TemplateResponse(
        "book_doctor.html",
        {
            "request": request,
            "doctor_data": doctors
        }
    )