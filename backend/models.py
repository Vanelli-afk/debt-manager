from sqlalchemy import create_engine, Column, Integer, Decimal, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

db = create_engine("sqlite:///backend/database/data.db")

Base = declarative_base()

class Client(Base):
    __tablename__ = "clients"

    id = Column("id", Integer, primary_key=True, index=True, autoincrement=True)
    name = Column("name", String, nullable=False)
    cpf = Column("cpf", String, nullable=False)
    email = Column("email", String, nullable=False)

    address = relationship("Adress", uselist=False)

class Address(Base):
    __tablename__ = "addresses"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    zip_code = Column("zip_code", String, nullable=True)       
    number = Column("number", String, nullable=True)
    complement = Column("complement", String, nullable=True)

    client_id = Column("client_id", Integer, ForeignKey("clients.id"), unique=True) 

class Debt(Base):
    __tablename__ = "debts"

    id = Column("id", Integer, primary_key=True, index=True, autoincrement=True)
    client = Column("client_id", ForeignKey("clients.id"))
    amount = Column("amount", Decimal(10, 2), nullable=False)
    description = Column("description", String, nullable=False)
    context = Column("context", String, nullable=False)