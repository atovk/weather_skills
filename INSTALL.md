# 安装指南

## ✅ 已完成的安装步骤

项目模块 `weather_skill` 已成功安装到您的 Python 环境中！

### 安装方式

使用了以下命令进行开发模式安装：

```bash
pip3 install -e .
```

这种安装方式的优点：

- ✅ 可以在任何地方导入 `weather_skill` 模块
- ✅ 修改代码后无需重新安装，立即生效
- ✅ 所有依赖（如 `requests`）自动安装

## 📦 已安装的内容

### 核心模块

```python
from weather_skill import WeatherSkill
from weather_skill import WeatherData, WeatherCondition
from weather_skill import ForecastData
```

### 依赖包

- `requests>=2.31.0` - HTTP 请求库

## 🚀 验证安装

### 1. 验证模块导入

```bash
python3 -c "from weather_skill import WeatherSkill; print('安装成功')"
```

### 2. 运行快速示例

```bash
python3 quickstart.py
```

### 3. 运行完整示例

```bash
python3 examples/weather_examples.py
```

### 4. 运行单元测试

```bash
python3 tests/test_weather_skill.py
```

## 🔑 配置 API Key

要使用真实的天气数据，需要配置 OpenWeatherMap API Key：

### 步骤 1: 获取 API Key

1. 访问 <https://openweathermap.org/api>
2. 注册免费账号
3. 在账户设置中获取 API Key

### 步骤 2: 设置环境变量

```bash
# Linux/macOS
export OPENWEATHER_API_KEY='your_api_key_here'

# 永久设置（添加到 ~/.bashrc 或 ~/.zshrc）
echo "export OPENWEATHER_API_KEY='your_api_key_here'" >> ~/.zshrc
source ~/.zshrc

# Windows
set OPENWEATHER_API_KEY=your_api_key_here
```

### 步骤 3: 使用模块

```python
from weather_skill import WeatherSkill

# 自动从环境变量读取 API Key
skill = WeatherSkill()

# 查询天气
weather = skill.get_current_weather("北京")
print(weather.format_summary())
```

## 📝 使用示例

### 基础使用

```python
from weather_skill import WeatherSkill

skill = WeatherSkill()
weather = skill.get_current_weather("上海")
print(f"温度: {weather.temperature}°C")
```

### 查询预报

```python
forecast = skill.get_forecast("广州", days=3)
print(forecast.format_summary())
```

### 多城市查询

```python
cities = ["北京", "上海", "深圳", "成都"]
for city in cities:
    weather = skill.get_current_weather(city)
    print(f"{city}: {weather.temperature}°C")
```

## 🔧 开发工具安装（可选）

如果需要开发和测试，可以安装开发依赖：

```bash
pip3 install -e ".[dev]"
```

这会安装：

- `pytest` - 测试框架
- `pytest-cov` - 代码覆盖率
- `black` - 代码格式化
- `flake8` - 代码检查

## 🗑️ 卸载

如果需要卸载模块：

```bash
pip3 uninstall weather-skill
```

## 📂 项目结构

```
demo_skills/
├── weather_skill/          # 已安装的核心模块
│   ├── __init__.py
│   ├── skill.py
│   ├── models.py
│   ├── config.py
│   └── exceptions.py
├── examples/               # 使用示例
├── tests/                  # 单元测试
├── setup.py               # 安装配置
└── requirements.txt       # 依赖列表
```

## ❓ 常见问题

### Q: 为什么使用 `-e` 参数？

A: `-e` 表示 editable（可编辑）模式，修改源代码后无需重新安装即可生效。

### Q: 如何在其他项目中使用？

A: 有两种方式：

1. **开发模式**（推荐用于开发）：

   ```bash
   cd /path/to/demo_skills
   pip3 install -e .
   ```

2. **普通安装**（推荐用于生产）：

   ```bash
   pip3 install /path/to/demo_skills
   ```

### Q: 如何更新模块？

A: 如果是开发模式安装，修改代码后自动生效。如果是普通安装，需要重新安装：

```bash
pip3 install --upgrade /path/to/demo_skills
```

## ✅ 安装成功确认

如果您看到以下输出，说明安装成功：

```bash
$ python3 -c "from weather_skill import WeatherSkill; print('✅ 安装成功！')"
✅ 安装成功！
```

---

**祝您使用愉快！** 🌦️
