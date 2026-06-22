from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"))
    from_wallet = Column(String)
    to_wallet = Column(String)
    amount = Column(Numeric(18, 7))
    tx_hash = Column(String)
    status = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())