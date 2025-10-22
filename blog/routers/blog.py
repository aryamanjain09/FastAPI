from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..  import schemas,database,models
from sqlalchemy.orm import Session
from typing import List

router = APIRouter()


@router.get('/blog')
def all(db : Session = Depends(database.get_db)):
    blogs = db.query(models.Blog).all()
    return blogs