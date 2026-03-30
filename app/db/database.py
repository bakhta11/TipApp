#from sqlalchemy import create_engine
#from sqlalchemy.orm import sessionmaker
#from app.core.config import DATABASE_URL

#engine = create_engine(DATABASE_URL)
#SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import time

DATABASE_URL = "postgresql://postgres:postgres@db:5432/postgres"

# Retry connection (უფრო ძლიერი ვერსია)
MAX_RETRIES = 20
RETRY_DELAY = 2  # seconds

engine = None

for i in range(MAX_RETRIES):
    try:
        engine = create_engine(DATABASE_URL)
        conn = engine.connect()
        conn.close()
        print("✅ Connected to database!")
        break
    except Exception as e:
        print(f"⏳ Waiting for database... ({i+1}/{MAX_RETRIES})")
        time.sleep(RETRY_DELAY)
else:
    raise Exception("❌ Could not connect to database")

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()