# 使用官方 Python 轻量级镜像
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 防止 Python 生成 .pyc 文件
ENV PYTHONDONTWRITEBYTECODE=1
# 确保 Python 输出直接打印到终端
ENV PYTHONUNBUFFERED=1

# 安装依赖
COPY deployment/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制源代码
# 注意：这里假设构建上下文是项目根目录
COPY weather_skill /app/weather_skill
COPY deployment/app.py /app/

# 暴露端口
EXPOSE 8000

# 启动服务
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
