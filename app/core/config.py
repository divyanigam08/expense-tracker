import os
from dotenv import load_dotenv

load_dotenv()  # Load from .env if present

SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

# DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://expense_user:expense_pass@db:5432/expense_db")
