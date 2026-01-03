from core.config import settings
from fastapi import FastAPI
app = FastAPI()

app = FastAPI(title=settings.PROJECT_NAME, version=settings.API_V1_STR)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Blog Application!🚀"}


