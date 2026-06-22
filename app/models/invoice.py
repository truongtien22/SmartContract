from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    asset = Column(String, default="XLM")
    description = Column(String, nullable=True)
    status = Column(String, default="PENDING")
    tx_hash = Column(String, nullable=True)
    merchant_id = Column(Integer, ForeignKey("users.id"))

    merchant = relationship("User", back_populates="invoices")

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    from_wallet = Column(String, nullable=False)
    to_wallet = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    tx_hash = Column(String, nullable=False)
    status = Column(String, nullable=False)
