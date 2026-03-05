from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Connection URL (Matches your docker-compose credentials)
# Format: postgresql://user:password@host:port/dbname
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/esg_platform_db"

# 2. Create the Database Engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Create the Session Class (Used for making queries)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create the "Base" class (All models inherit from this)
Base = declarative_base()

# 5. Dependency (Used in FastAPI endpoints later)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()