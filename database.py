from sqlalchemy import create_engine, Integer, Column, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./love.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class Love(Base):
    __tablename__ = "love"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    crush_name = Column(String)
    percentage = Column(Integer)


Base.metadata.create_all(bind=engine)