from fastapi import FastAPI

app = FastAPI(title="Чат для людей")

@app.get("/")
async def root():
    return {"message": "Чат запущен! Готов к общению."}