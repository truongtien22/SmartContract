from pydantic import BaseModel

class InvoiceCreate(BaseModel):
    amount: float
    asset: str = "XLM"
    description: str
    merchant_id: int

class CompletePayRequest(BaseModel):
    sender_secret: str
    xlm_amount_pay: float
