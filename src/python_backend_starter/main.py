from fastapi import FastAPI

app = FastAPI(title="Python Backend Starter")


@app.get("/")
def read_root():
    return {"message": "Hello, Python backend!"}


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "python-backend-starter"}
