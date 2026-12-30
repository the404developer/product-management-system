import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

load_dotenv()

db_url = os.getenv("DATABASE_URL")

if not db_url:
    raise ValueError("DATABASE_URL environment variable not set")

engine = create_engine(
    db_url,
    echo=False,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    bind=engine
)