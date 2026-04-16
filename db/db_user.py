from db.hash import Hash
from sqlalchemy.orm.session import Session
from schemas import UserBase
from db.models import DbUser
from fastapi import HTTPException


def create_user(db: Session, request: UserBase):
    new_user = DbUser(
        aadhar_number=Hash.bcrypt(request.aadhar_number),
        username=request.username,
        email=request.email,
        # Basic Info
        age=request.age,
        gender=request.gender,
        phone=request.phone,
        current_location=request.current_location,
        native_place=request.native_place,

        # Health Info
        blood_group=request.blood_group,
        chronic_disease=request.chronic_disease,
        allergies=request.allergies,
        height=request.height,
        weight=request.weight,
        blood_pressure=request.blood_pressure,
        blood_sugar=request.blood_sugar,

        # Work Info
        occupation=request.occupation,
        work_hours=request.work_hours,
        workplace_injury=request.workplace_injury,

        # Access & Mental Health
        insurance=request.insurance,
        stress_level=request.stress_level
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user



def get_user(db: Session, aadhar: str):
    all_users = db.query(DbUser).all()
    for user in all_users:
        if Hash.verify(user.aadhar_number, aadhar):  # compare hash
            return user
    return None




def update_user(db: Session, aadhar: str, request: UserBase):
    user = db.query(DbUser).filter(DbUser.aadhar_number == aadhar)

    user.update({
        DbUser.username: request.username,
        DbUser.email: request.email,

        DbUser.age: request.age,
        DbUser.gender: request.gender,
        DbUser.phone: request.phone,
        DbUser.current_location: request.current_location,
        DbUser.native_place: request.native_place,

        DbUser.blood_group: request.blood_group,
        DbUser.chronic_disease: request.chronic_disease,
        DbUser.allergies: request.allergies,
        DbUser.height: request.height,
        DbUser.weight: request.weight,
        DbUser.blood_pressure: request.blood_pressure,
        DbUser.blood_sugar: request.blood_sugar,

        DbUser.occupation: request.occupation,
        DbUser.work_hours: request.work_hours,
        DbUser.workplace_injury: request.workplace_injury,

        DbUser.insurance: request.insurance,
        DbUser.stress_level: request.stress_level
    })

    db.commit()
    return "User Updated Successfully"


def delete_user(db: Session, aadhar: str):
    users = db.query(DbUser).all()
    for user in users:
        if Hash.verify(user.aadhar_number, aadhar):
            db.delete(user)
            db.commit()
            return "OK"
    
    raise HTTPException(status_code=404, detail="User not found")


