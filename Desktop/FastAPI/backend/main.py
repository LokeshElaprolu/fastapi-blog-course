from fastapi import FastAPI
import uvicorn
from core.config import settings

# app = FastAPI(title= "Blog",vesion="0.1.0")
app = FastAPI(title=settings.PROJECT_TITLE, version=settings.PROJECT_VERSION)


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
