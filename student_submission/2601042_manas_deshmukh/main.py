from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
app = FastAPI()

@app.get("/")
def demo():
    return FileResponse("index.html")


@app.get("/script.js")
def javascript():
    return FileResponse("script.js")

class CalInput(BaseModel):
    num1: int
    num2: int

@app.get("/health")
def health():
    return {"message": "Everything is fine"}

@app.post("/addition")
def add(data: CalInput):
    result = data.num1 + data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }

@app.post("/subtraction")
def subtract(data: CalInput):
    result = data.num1 - data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }

@app.post("/multiplication")
def multiply(data: CalInput):
    result = data.num1 * data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }

@app.post("/division")
def divide(data: CalInput):
    if data.num2 == 0:
        return {"error": "Cannot divide by zero"}

    result = data.num1 / data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }
