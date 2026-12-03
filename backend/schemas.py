# Schemas: definem o JSON aceito pelo servidor e validam os campos obrigatórios.
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional, Literal


class ClientSchema(BaseModel):
    name: str = Field(min_length=1)    # obrigatório, não pode ser vazio
    cpf: str = Field(min_length=1)     # obrigatório, não pode ser vazio
    email: EmailStr                    # obrigatório, precisa ser um e-mail válido


class AddressSchema(BaseModel):
    zip_code: Optional[str] = None
    address_number: Optional[str] = None
    complement: Optional[str] = None


class DebtSchema(BaseModel):
    client: ClientSchema
    address: Optional[AddressSchema] = None
    debt_amount: float = Field(gt=0)               # obrigatório, maior que zero
    description: str = Field(min_length=1)         # obrigatório, não pode ser vazio
    status: Literal["Pending", "Paid"]             # obrigatório, só esses dois valores
    court_case_number: Optional[str] = None
    receipt: Optional[str] = None                  # PDF em base64

    # O comprovante, se existir, precisa ser um PDF em base64
    @field_validator("receipt")
    @classmethod
    def check_receipt(cls, value):
        if value is not None and not value.startswith("data:application/pdf;base64,"):
            raise ValueError("O comprovante deve ser um PDF")
        return value
