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