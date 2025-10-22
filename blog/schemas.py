from pydantic import BaseModel

class blog(BaseModel):
    title: str
    body: str
    
class showuser(BaseModel):
    name: str
    email: str
    class Config():
        orm_mode = True
        
class showblog(BaseModel):
    title: str
    creator: showuser
    class Config():
        orm_mode = True
    
class user(BaseModel):
    name: str
    email: str
    password: str
    
