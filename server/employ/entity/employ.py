from sqlmodel import Field, SQLModel

class Employ(SQLModel, table=True):
    __tablename__ = "employ"  # 显式指定表名，不写默认也是类名小写
    id: int | None = Field(default=None, primary_key=True)
    name: str
    store_name: str
    age: int | None = None