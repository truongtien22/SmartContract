from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Thay password và tên database của bạn vào đây
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:11072001@localhost:5432/SmartContract"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Chỉ giữ lại Base ở đây để làm gốc kết nối cho tất cả các file model khác
Base = declarative_base()

# Hàm Dependency lấy session kết nối
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
