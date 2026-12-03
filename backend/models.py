# Modelo do banco: uma única tabela "debts" com todos os campos da dívida.
import os
from sqlalchemy import create_engine, Column, Integer, Float, String, Text
from sqlalchemy.orm import declarative_base

# 1: usei "os" pra garantir que a pasta do banco existe e crio a conexão com o arquivo SQLite (rodar o servidor dentro de backend/)
os.makedirs("database", exist_ok=True)
db = create_engine("sqlite:///database/data.db")

Base = declarative_base()

class Debt(Base):
    __tablename__ = "debts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    # Obrigatórios
    client_name = Column(String, nullable=False)
    client_cpf = Column(String, nullable=False)
    client_email = Column(String, nullable=False)
    debt_amount = Column(Float, nullable=False)
    description = Column(String, nullable=False)
    status = Column(String, nullable=False)  # "Pending" ou "Paid"
    # Opcionais
    zip_code = Column(String)
    address_number = Column(String)
    complement = Column(String)
    court_case_number = Column(String)
    receipt = Column(Text)  # PDF convertido em texto base64


# Passo 2: cria a tabela no arquivo se ela ainda não existir
Base.metadata.create_all(db)
