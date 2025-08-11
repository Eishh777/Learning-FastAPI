from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

@app.get('/')
def index():
    return {'data': {'name' : 'Eishmeeta'}}
@app.get('/blog')
def allblogs(limit, published: bool = True, sort: Optional[str]= None):
    if published:
        return {'data' : f'{limit} published blogs from the database'}
    else:
        return {'data' : f'{limit} blogs from the database'}


@app.get('/about') #path operation decorator, (/anout) -> this is the path
def about(): #path operation function 
    return {'data': {'name' : 'Sushant'}}

@app.get('/blog/{id}')
def show(id: int):
    # fetch blog with id = id

    return {'data': int(id)}
 
@app.get('/blog/{id}/comments')
def comments(id):
    return({'data' : {'1':'hello', '2': 'world'}})


#pydantic models


class Blog(BaseModel): #pydantic model for request body
    title: str 
    body: str
    published: Optional[bool] = None #default value is None
   


@app.post('/blog') #create a blog
# path operation decorator for post request
# path operation function for post request
def create_blog(request: Blog):
    
    return {'data': f'blog created with title {request.title}'}
