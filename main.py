from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def index():
    list = [1 ,2 ,4 ,5 ]
    sum = 0
    for item in list:
        sum = sum + item
        A = 10
    A = 10
    return {"sum":sum}


@app.get("/about")
def about():
    return "about"


