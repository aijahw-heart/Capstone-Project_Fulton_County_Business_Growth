from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./fulton_business.db"
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class Economy(Base):
    __tablename__ = "economy"

    id = Column(Integer, primary_key=True, index=True)
    tract_id = Column(String, index=True)
    county = Column(String)
    state = Column(String)
    year = Column(Integer, index=True)
    loans_growth = Column(Float)
    business_growth = Column(Float)


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
