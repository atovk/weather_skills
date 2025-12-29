# Weather Skill 部署指南

本项目支持通过 Docker 容器化部署，提供 RESTful API 服务。

## 1. 准备工作

确保已安装 Docker。

## 2. 构建镜像

在项目根目录下运行：

```bash
docker build -t weather-skill:v1 -f deployment/Dockerfile .
```

## 3. 运行容器

使用您的 API Key 启动服务：

```bash
docker run -d \
  --name my-weather-service \
  -p 8000:8000 \
  -e OPENWEATHER_API_KEY='your_api_key_here' \
  weather-skill:v1
```

## 4. 验证服务

服务启动后，访问以下地址：

- **API 文档 (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **健康检查**: [http://localhost:8000/health](http://localhost:8000/health)

### 测试调用

**获取北京天气:**

```bash
curl "http://localhost:8000/weather/current?city=Beijing"
```

**获取上海未来3天预报:**

```bash
curl "http://localhost:8000/weather/forecast?city=Shanghai&days=3"
```

## 5. 目录结构

```
deployment/
├── app.py              # FastAPI 服务入口
├── Dockerfile          # Docker 构建文件
└── requirements.txt    # 服务依赖
```
