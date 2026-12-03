from fastapi import FastAPI, Depends, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from models import Debt
from schemas import DebtSchema
from dependencies import get_session

app = FastAPI()

# Libera o acesso só para o cliente web (porta 5500) e só para os métodos usados (CORS)
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5500"],
                   allow_methods=["GET", "POST", "DELETE"], allow_headers=["Content-Type"])


def debt_to_json(d):
    """Converte uma linha do banco (Debt) no JSON do contrato da API."""
    # Passo 1: se nenhum campo de endereço foi preenchido, address é null
    address = None
    if d.zip_code or d.address_number or d.complement:
        address = {"zip_code": d.zip_code, "address_number": d.address_number, "complement": d.complement}
    # Passo 2: monta o dicionário final
    return {
        "id": d.id,
        "client": {"name": d.client_name, "cpf": d.client_cpf, "email": d.client_email},
        "address": address,
        "debt_amount": d.debt_amount,
        "description": d.description,
        "status": d.status,
        "court_case_number": d.court_case_number,
        "receipt": d.receipt,
    }


@app.get("/debts")
def list_debts(session: Session = Depends(get_session)):
    """GET /debts: devolve a lista de todas as dívidas (200)."""
    # Passo 1: busca todas as linhas da tabela
    debts = session.query(Debt).all()

    #  Passo 2: converte cada linha em JSON
    return [debt_to_json(d) for d in debts]

@app.post("/debts", status_code=201)
def create_debt(data: DebtSchema, session: Session = Depends(get_session)):
    """POST /debts: cadastra uma dívida (201). Dados inválidos geram 422 automaticamente."""
    # Passo 1: o FastAPI já validou o JSON com o DebtSchema (campos obrigatórios)
    # Passo 2: sem endereço, usa um dicionário vazio para evitar erro
    if data.address:
        address = data.adress.model_dump() # converte em dicionario
    else:
        address = {}

    # Passo 3: cria a linha do banco com os dados recebidos
    debt = Debt(
        client_name=data.client.name,
        client_cpf=data.client.cpf,
        client_email=data.client.email,

        # por isso o model_dump:
        zip_code=address.get("zip_code"), 
        address_number=address.get("address_number"), 
        complement=address.get("complement"),

        debt_amount=data.debt_amount,
        description=data.description,
        status=data.status,
        court_case_number=data.court_case_number,
        receipt=data.receipt,
    )
    # Passo 4: grava no banco (o id é gerado aqui)
    session.add(debt)
    session.commit()
    session.refresh(debt) # re-le o banco e atualiza a varivel
    
    # Passo 5: devolve a dívida criada, já com o id
    return debt_to_json(debt)


@app.delete("/debts/{debt_id}", status_code=204)
def delete_debt(debt_id: int, session: Session = Depends(get_session)):
    """DELETE /debts/{id}: exclui a dívida (204) ou responde 404 se não existir."""
    
    debt = session.get(Debt, debt_id)
    
    if debt is None:
        raise HTTPException(status_code=404, detail="Dívida não encontrada")
    session.delete(debt)
    session.commit()
    
    return Response(status_code=204)
