from fastapi import FastAPI

app = FastAPI()

# 安装FastAPI: 命令行终端：pip install "fastapi[standard]"
# 会安装到.venv的Lib里
# 启动：pycharm编辑配置里选module,填fastapi。参数：dev main.py

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}