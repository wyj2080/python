FROM python:3.15.2-slim

#容器内目录
WORKDIR /usr/src/app

#复制到容器里
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

#把Dockerfile目录下所有文件复制到容器内
COPY . .

# 生产环境启动命令（替代开发环境的 fastapi dev main.py）
CMD ["fastapi", "run", "app/main.py", "--port", "8000"]