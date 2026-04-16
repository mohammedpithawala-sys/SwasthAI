from fastapi import FastAPI
from db.database import Base, engine
from db import models
from routers import index_router, users
from routers import firstAidragmodel
from routers import doctors
from routers import associate
Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(users.router)   
app.include_router(firstAidragmodel.router)   
app.include_router(index_router.router)
app.include_router(doctors.router)
app.include_router(associate.router)
