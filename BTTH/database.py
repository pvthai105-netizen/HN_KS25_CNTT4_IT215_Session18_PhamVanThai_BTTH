from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

URL_DB = "mysql+pymysql://root:123456$@localhost:3306/department_db"

Base = declarative_base()
engine = create_engine(URL_DB)
LocalSession = sessionmaker(autoflush=False, autocommit=False, expire_on_commit=False, bind=engine)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()
    