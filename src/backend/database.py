from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./fulton_business.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Economy(Base):
    __tablename__ = "economy"
    id = Column(Integer, primary_key=True, index=True)
    tract_id = Column(String, index=True)
    county = Column(String)
    state = Column(String)
    year = Column(Integer)
    loans_growth = Column(Float)
    business_growth = Column(Float)


def init_db():
    Base.metadata.create_all(bind=engine)
