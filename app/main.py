import os

from fastapi import FastAPI

from app.routes import router

app = FastAPI(title=os.getenv("APP_NAME", "Retail Practice API"))
app.include_router(router)


@app.get("/")
def home():
    return {"message": "Welcome"}
