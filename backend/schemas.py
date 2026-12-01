from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Literal
from decimal import Decimal

class ClientSchema(BaseModel):
    name: str
    cpf: str
    email: EmailStr
    address: Optional[AddressSchema] = None

class DebtSchema(BaseModel):
    client_id: int
    amount: Decimal = Field(gt=0)
    description: str
    context: Literal["Pending", "Paid"]

class AddressSchema(BaseModel):
    zip_code: Optional[str] = None
    number: Optional[str] = None
    complement: Optional[str] = None

