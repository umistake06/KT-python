from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from . import models, database

router = APIRouter(prefix="", tags=["posts"])
templates = Jinja2Templates(directory="templates")

@router.get("/")
def index(request: Request, db: Session = Depends(database.get_db)):
    posts = db.query(models.Post).order_by(models.Post.created_at.desc()).all()
    current_user = None
    if "user_id" in request.session:
        current_user = db.query(models.User).filter(models.User.id == request.session["user_id"]).first()
    
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "posts": posts,
            "current_user": current_user
        }
    )