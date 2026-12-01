from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

# O registro de dívida deve conter as informações: (apenas inserção (POST), listagem
# (GET) e exclusão (DELETE). Atualização não é necessário realizar.)

app.mount("/static", 
        StaticFiles(directory="frontend"),
        name="static")

@app.get("/")
async def home():
    return FileResponse("frontend/index.html")

@app.post("/")
async def create_debt():
    return {"message": "Debt created successfully."}

@app.get("/")
async def list_debts():
    return {"message": "List of debts will be displayed here."}

@app.delete("/")
async def delete_debt():
    return {"message": "Debt deleted successfully."}
