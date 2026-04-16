from db.hash import Hash
from sqlalchemy.orm import Session
from db.models import DbDoctor
from schemas import DoctorBase
from fastapi import HTTPException


def create_doctor(db: Session, request: DoctorBase):
    new_doctor = DbDoctor(
        username=request.username,
        password=Hash.bcrypt(request.password),
        doctor_name=request.doctor_name,
        email=request.email,
        specialization=request.specialization,
        phone=request.phone,
        hospital=request.hospital,
        experience_years=request.experience_years,
        consultation_fee=request.consultation_fee,
        available_days=request.available_days
    )

    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)
    return new_doctor



def get_doctor(db: Session, username: str):
    return db.query(DbDoctor).filter(DbDoctor.username == username).first()

def get_all_doctors(db: Session):
    return db.query(DbDoctor).all()



def update_doctor(db: Session, email: str, request: DoctorBase):
    doctor = db.query(DbDoctor).filter(DbDoctor.email == email)

    if not doctor.first():
        raise HTTPException(status_code=404, detail="Doctor not found")

    update_data = {k: v for k, v in request.dict().items() if v is not None}

    doctor.update(update_data)
    db.commit()
    return "Doctor Updated Successfully"

def delete_doctor(db: Session, email: str):
    doctor = db.query(DbDoctor).filter(DbDoctor.email == email).first()
    db.delete(doctor)
    db.commit()
    return "Doctor Deleted Successfully"