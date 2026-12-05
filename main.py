from fastapi import FastAPI

app = FastAPI()

# 安装FastAPI: 命令行终端：pip install "fastapi[standard]"
# 会安装到.venv的Lib里
# 安装数据库连接：pip install sqlmodel
# 安装mysql驱动：pip install pymysql
# 启动：pycharm编辑配置里选module,填fastapi。参数：dev main.py

# 打包到服务器
# 生成项目依赖说明，命令行终端：pip freeze > requirements.txt
# 进到Dockerfile目录下：
# docker build --progress=plain -t mypy .
# docker run -itd -p 8000:8000 --name myPython --restart always mypy


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

from server.employ.controller import api_router as employ_router
from server.order import api_router as order_router

# 挂载各业务模块的路由
app.include_router(employ_router)
app.include_router(order_router)