from fastapi import FastAPI, Depends
from routers.router import router as course_router
from database import Base, engine

Base.metadata.create_all(engine)

app = FastAPI()
app.include_router(course_router)

@app.get("/")
def home():
    return {
        "message": "Success!"
    }
