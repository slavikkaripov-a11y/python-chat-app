from fastapi import FastAPI
from app.db.database import engine, Base
from app.routers import auth

Base.metadata.create_all(bind=engine)  # создаст таблицы в БД

app = FastAPI(title="Чат для людей")
app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "Чат запущен! Готов к общению."}