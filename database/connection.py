from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATA_BASE  = "sqlite:///./database/library.db"

engine = create_engine(
    DATA_BASE,
    echo=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine 
)

def get_session():
    try:
        Session = SessionLocal
        session = Session()
        yield session
    finally:  # executa independente do que acontecer erro ou qualquer coisa do tipo
        session.close()