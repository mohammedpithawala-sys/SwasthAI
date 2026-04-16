from schemas import UserBase
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from db import db_user
from schemas import UserDisplay 
from fastapi.templating import Jinja2Templates
from fastapi import Request
from fastapi.responses import HTMLResponse

templates = Jinja2Templates(directory="forms")

router = APIRouter(
    prefix='/user',
    tags=['user']
)

# Create user
@router.post('/create_user', response_model=UserDisplay)
def create_user(request: UserBase, db: Session = Depends(get_db)):
    return db_user.create_user(db, request)



@router.get("/find_user",response_model=UserDisplay)
def get_user(aadhar: str, db: Session = Depends(get_db)):
    return db_user.get_user(db, aadhar)



@router.put("/update_user")
def update_user(aadhar: str, request: UserBase, db: Session = Depends(get_db)):
    return db_user.update_user(db, aadhar, request)


@router.delete("/delete_user/", response_model=None)
def delete(aadhar: str, db: Session = Depends(get_db)):
    return db_user.delete_user(db, aadhar)


#------------------- Form Routes ------------------#

#create user form routes
@router.get("/create", response_class=HTMLResponse)
def create_user_page(request: Request):
    return templates.TemplateResponse("create_user.html", {"request": request})

#find user form routes
@router.get("/find", response_class=HTMLResponse)
def find_user_page(request: Request):
    return templates.TemplateResponse("find_user.html", {"request": request})


#update user form routes
@router.get("/update", response_class=HTMLResponse)
def update_user_page(request: Request):
    return templates.TemplateResponse("update_user.html", {"request": request})


#delete user form routes
@router.get("/delete", response_class=HTMLResponse)
def delete_user_page(request: Request):
    return templates.TemplateResponse("delete_user.html", {"request": request})

