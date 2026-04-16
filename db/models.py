from db.database import Base
from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import relationship



#-------patient-doctor association table-------#

patient_doctor = Table(
    "patient_doctor",
    Base.metadata,
    Column("patient_id", Integer, ForeignKey("users.id")),
    Column("doctor_id", Integer, ForeignKey("doctors.id"))
)


#------user model-------#

class DbUser(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    aadhar_number = Column(String, unique=True, index=True, nullable=False)

    # Basic Info
    username = Column(String, nullable=False)
    email = Column(String, nullable=False)
    age = Column(Integer)
    gender = Column(String)
    phone = Column(String)
    current_location = Column(String)
    native_place = Column(String)

    # Health Info
    blood_group = Column(String)
    chronic_disease = Column(String)
    allergies = Column(String)
    height = Column(Float)
    weight = Column(Float)
    blood_pressure = Column(String)
    blood_sugar = Column(String)

    # Work Info
    occupation = Column(String)
    work_hours = Column(Integer)
    workplace_injury = Column(String)

    # Healthcare Access & Mental Health
    insurance = Column(String)
    stress_level = Column(Integer)
    doctors = relationship(
        "DbDoctor",
        secondary= patient_doctor,
        back_populates="patients"
    )



#-------doctor model-------#




class DbDoctor(Base):
    __tablename__ = 'doctors'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    password = Column(String, nullable=False)

    # Basic Info
    doctor_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    age = Column(Integer)
    gender = Column(String)
    phone = Column(String)
    hospital = Column(String)
    clinic_address = Column(String)

    # Professional Info
    specialization = Column(String)
    qualification = Column(String)
    experience_years = Column(Integer)
    license_number = Column(String)

    # Consultation Details
    consultation_fee = Column(Float)
    available_days = Column(String)
    available_time = Column(String)

    # Performance / Ratings
    rating = Column(Float)
    total_patients = Column(Integer)
    patients = relationship(
        "DbUser",
        secondary=patient_doctor,
        back_populates="doctors"
    )



