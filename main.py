from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

# creating instance

app = FastAPI()

class Blog(BaseModel):
    title : str
    body : str
    published: bool | None = None


@app.post("/blog")
def create_blog(request: Blog):
    # return request
    return {'data' : f"Blog is created with title: {request.title}"}

# @app.get("/")
# def read_root():
#     return {"Hello": "World"}


# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: Union[str, None] = None):
#     return {"item_id": item_id, "q": q}