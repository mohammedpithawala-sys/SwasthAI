from pydantic import BaseModel
from typing import Optional


from typing import Optional
from pydantic import BaseModel

class UserBase(BaseModel):
    # Required fields
    aadhar_number: str
    username: str
    email: str

    # Basic Info
    age: Optional[int] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    current_location: Optional[str] = None
    native_place: Optional[str] = None

    # Health Info
    blood_group: Optional[str] = None
    chronic_disease: Optional[str] = None
    allergies: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    blood_pressure: Optional[str] = None
    blood_sugar: Optional[str] = None

    # Work Info
    occupation: Optional[str] = None
    work_hours: Optional[int] = None
    workplace_injury: Optional[str] = None

    # Healthcare Access & Mental Health
    insurance: Optional[str] = None
    stress_level: Optional[int] = None


class UserDisplay(BaseModel):
    id: int
    username: str
    email: str

    # Basic Info
    age: Optional[int] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    current_location: Optional[str] = None
    native_place: Optional[str] = None

    # Health Info
    blood_group: Optional[str] = None
    chronic_disease: Optional[str] = None
    allergies: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    blood_pressure: Optional[str] = None
    blood_sugar: Optional[str] = None

    # Work Info
    occupation: Optional[str] = None
    work_hours: Optional[int] = None
    workplace_injury: Optional[str] = None

    # Access & Mental Health
    insurance: Optional[str] = None
    stress_level: Optional[int] = None

    class Config:
        from_attributes = True 

#------- Doctor Schemas -------#

from pydantic import BaseModel
from typing import Optional


class DoctorBase(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None
    doctor_name: Optional[str] = None
    email: Optional[str] = None

    # Basic Info
    age: Optional[int] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    hospital: Optional[str] = None
    clinic_address: Optional[str] = None

    # Professional Info
    specialization: Optional[str] = None
    qualification: Optional[str] = None
    experience_years: Optional[int] = None
    license_number: Optional[str] = None

    # Consultation Details
    consultation_fee: Optional[float] = None
    available_days: Optional[str] = None
    available_time: Optional[str] = None

    # Performance
    rating: Optional[float] = None
    total_patients: Optional[int] = None

class DoctorDisplay(BaseModel):
    id: int
    doctor_name: str
    email: str
    specialization: Optional[str]
    hospital: Optional[str]
    experience_years: Optional[int]
    consultation_fee: Optional[float]
    rating: Optional[float]

    class Config:
        orm_mode = True