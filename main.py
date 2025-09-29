from fastapi import FastAPI

app = FastAPI()


@app.get("/") #its a route to the root endpoint
def index():
    return "hey"


@app.get("/about")
def about():
    return {'data' : {'about page'}}

