from fastapi import FastAPI

app = FastAPI(
    title="CalcFlow API",
    description="A simple calculator REST API",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CalcFlow API"
    }

@app.get("/add")
def add(a: float, b: float):
    result = a + b

    return {
        "operation": "add",
        "a": a,
        "b": b,
        "result": result
    }

@app.get("/subtract")
def subtract(a: float, b: float):
    result = a - b

    return{
        "operation": "subtract",
        "a": a,
        "b": b,
        "result": result
    }


@app.get("/multiply")
def multiply(a: float, b: float):
    result = a * b

    return {
        "operation": "multiply",
        "a": a,
        "b": b,
        "result": result
    }

@app.get("/divide")
def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot divide by zero"
        )

    result = a / b

    return {
        "operation": "divide",
        "a": a,
        "b": b,
        "result": result
    }


