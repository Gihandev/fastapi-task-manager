from fastapi import FastAPI
from .database import engine
from .db_models import Base
from .routes import router

app = FastAPI()  

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


app = FastAPI()
app.include_router(router)

@app.get("/")
def read_root():
    return {"Hello": "World"}