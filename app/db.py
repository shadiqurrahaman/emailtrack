from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import os

# Read database URL from environment and normalize the scheme if necessary.
# SQLAlchemy expects 'postgresql://' (not 'postgres://') for the PG dialect.
database_url = os.getenv("DATABASE_URL")
if database_url and database_url.startswith("postgres://"):
	database_url = database_url.replace("postgres://", "postgresql://", 1)

# Fallback to a local sqlite DB for safety in development if not provided
if not database_url:
	database_url = "sqlite:///./dev.db"

# If using SQLite (dev fallback) we need to set check_same_thread
connect_args = {}
if database_url.startswith("sqlite:"):
	connect_args = {"check_same_thread": False}

engine = create_engine(database_url, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()


# Dependency for FastAPI routes
def get_db():
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()