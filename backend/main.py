
from fastapi import FastAPI
from pydantic import BaseModel
from backend.routes.expenses import router as expenses_router

app = FastAPI()

app.include_router(expenses_router)
