from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def greet():
    return {"Hello, welcome to fastapi server"}
