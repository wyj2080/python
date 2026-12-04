from sqlmodel import Field, Session, SQLModel, create_engine, select
from db_config import DATABASE_URL

class Employ(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    store_name: str
    age: int | None = None

engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def create_employs():
    employ1 = Employ(name="aa", store_name="s1")
    employ2 = Employ(name="bb", store_name="s2")
    employ3 = Employ(name="cc", store_name="s3", age=24)

    with Session(engine) as session:
        session.add(employ1)
        session.add(employ2)
        session.add(employ3)
        session.commit()

def select_employs():
    with Session(engine) as session:
        statement = select(Employ)
        results = session.exec(statement)
        for hero in results:
            print(hero)


# create_employs()
select_employs()