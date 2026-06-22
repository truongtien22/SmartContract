from fastapi import FastAPI
from app.routers import auth, invoices, payments  # Nạp 3 file router mới tách biệt

app = FastAPI(title="SmartPay AI Enterprise Backend", version="2.0.0")

# Đăng ký bộ 3 mảnh ghép router vào hệ thống chính thức
app.include_router(auth.router)
app.include_router(invoices.router)
app.include_router(payments.router)

@app.get("/", tags=["Trang chủ"])
def home():
    return {"message": "Hệ thống SmartPay AI chạy kiến trúc Service-Oriented mượt mà!"}

