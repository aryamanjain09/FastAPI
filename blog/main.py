from fastapi import FastAPI, Depends, status, Response, HTTPException
from . import schemas,models
from .database import engine,get_db
from sqlalchemy.orm import Session
from .routers import blog

app = FastAPI()
models.Base.metadata.create_all(engine)

app.include_router(blog.router)
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
    
    
@app.post('/blog',status_code=status.HTTP_201_CREATED,tags=['blog'])
def create(request: schemas.blog, db : Session = Depends(get_db)):
    new_blog = models.Blog(title=request.title, body = request.body,user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

# @app.get('/blog',tags=['blog'])
# def all(db : Session = Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs

@app.get('/blog/{id}',status_code=200,response_model=schemas.showblog,tags=['blog']) 
def show(id, response: Response, db : Session = Depends(get_db)):
    blogs = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blogs:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail = f"blog {id} NA")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return f"blog {id} NA"
    return blogs

@app.delete('/blog/{id}',status_code=status.HTTP_200_OK,tags=['blog'])
def destroy(id,db : Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).delete(synchronize_session=False)
    db.commit()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail = f"blog {id} NA")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return f"blog {id} NA"
    return f"Blog {id} deleted"



@app.put('/blog/{id}',status_code=status.HTTP_202_ACCEPTED,tags=['blog'])
def update(id, request : schemas.blog, db : Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail = f"blog {id} NA")
    blog.update(request.dict())
    db.commit()
    return f"Blog {id} updated"




@app.post('/user',status_code=status.HTTP_201_CREATED,response_model=schemas.showuser,tags=['userf'])
def create_user(request: schemas.user, db : Session = Depends(get_db)):
    new_user = models.user(name = request.name, email = request.email, password = request.password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user