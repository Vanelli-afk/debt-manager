# Entrega uma sessão do banco para cada requisição.
from sqlalchemy.orm import sessionmaker
from models import db

Session = sessionmaker(bind=db)

def get_session():
    session = Session()      # abre a sessão
    try:
        yield session        # entrega para a rota usar
    finally:
        session.close()      # fecha a sessão no fim da requisição