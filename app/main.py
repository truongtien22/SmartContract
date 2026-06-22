from fastapi import FastAPI
from app.routers.dashboard import router as dashboard_router
from app.routers import auth
from app.routers import invoices
from app.routers import payments

from app.routers.payment_router import router as payment_router

app = FastAPI(
    title="SmartPay AI System Backend",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(invoices.router)
app.include_router(payments.router)
app.include_router(payment_router)
app.include_router(dashboard_router)

@app.get("/")
def home():
    return {"message": "SmartPay API Running"}