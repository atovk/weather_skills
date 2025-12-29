# Weather Skill 🌦️

一个功能完整的天气查询技能模块，提供实时天气查询、天气预报等功能。

## ✨ 特性

- ✅ **实时天气查询** - 获取全球任意城市的实时天气信息
- ✅ **天气预报** - 查询未来天气预报（支持 1-5 天）
- ✅ **多种查询方式** - 支持城市名、国家代码、经纬度查询
- ✅ **智能缓存** - 内置缓存机制，减少 API 调用，提升响应速度
- ✅ **完善的异常处理** - 友好的错误提示和异常处理
- ✅ **结构化数据** - 规范的数据模型，易于集成和扩展
- ✅ **多语言支持** - 支持中文等多种语言
- ✅ **单位可配置** - 支持摄氏度、华氏度、开尔文等温度单位

## 📦 安装

### 1. 克隆或下载项目

```bash
git clone <repository_url>
cd demo_skills
```

### 2. 安装依赖

```bash
pip install requests
```

或使用 requirements.txt：

```bash
pip install -r requirements.txt
```

### 3. 获取 API Key

1. 访问 [OpenWeatherMap](https://openweathermap.org/api)
2. 注册免费账号
3. 在账户设置中获取 API Key

### 4. 配置 API Key

设置环境变量：

```bash
# Linux/macOS
export OPENWEATHER_API_KEY='your_api_key_here'

# Windows
set OPENWEATHER_API_KEY=your_api_key_here
```

或在代码中直接传入：

```python
skill = WeatherSkill(api_key="your_api_key_here")
```

## 🚀 快速开始

### 基础使用

```python
from weather_skill import WeatherSkill

# 创建技能实例
skill = WeatherSkill()

# 查询天气
weather = skill.get_current_weather("北京")
print(weather.format_summary())
```

输出示例：

```
🌍 城市: Beijing, CN
🌤️  天气: 晴天 - 晴朗
🌡️  温度: 20.5°C (体感 19.0°C)
📊 温度范围: 18.0°C ~ 23.0°C
💧 湿度: 65%
🎈 气压: 1013 hPa
💨 风速: 3.5 m/s
☁️  云量: 10%
👁️  可见度: 10.0 km
🌅 日出: 06:30
🌇 日落: 18:45
⏰ 更新时间: 2025-12-29 14:30:00
```

### 查询天气预报

```python
# 获取未来3天的天气预报
forecast = skill.get_forecast("上海", days=3)
print(forecast.format_summary())
```

### 使用国家代码

```python
# 查询美国纽约的天气
weather = skill.get_current_weather("New York", country_code="US")
print(f"温度: {weather.temperature}°C")
```

### 根据经纬度查询

```python
# 根据经纬度查询（北京：39.9042°N, 116.4074°E）
weather = skill.get_weather_by_coordinates(lat=39.9042, lon=116.4074)
print(weather.format_summary())
```

## 📖 API 文档

### WeatherSkill 类

#### 初始化

```python
WeatherSkill(
    api_key: Optional[str] = None,
    units: str = "metric",
    lang: str = "zh_cn",
    cache_enabled: bool = True
)
```

**参数:**

- `api_key`: OpenWeatherMap API Key（可选，从环境变量读取）
- `units`: 温度单位
  - `"metric"` - 摄氏度（默认）
  - `"imperial"` - 华氏度
  - `"standard"` - 开尔文
- `lang`: 语言设置（默认: zh_cn）
- `cache_enabled`: 是否启用缓存（默认: True）

#### 方法

##### get_current_weather()

获取当前天气信息

```python
get_current_weather(
    city: str,
    country_code: Optional[str] = None,
    use_cache: bool = True
) -> WeatherData
```

**参数:**

- `city`: 城市名称
- `country_code`: 国家代码（可选）
- `use_cache`: 是否使用缓存

**返回:** `WeatherData` 对象

**异常:**

- `CityNotFoundError`: 城市未找到
- `APIConnectionError`: API 连接失败
- `APIResponseError`: API 响应错误

##### get_forecast()

获取天气预报

```python
get_forecast(
    city: str,
    country_code: Optional[str] = None,
    days: int = 5
) -> ForecastData
```

**参数:**

- `city`: 城市名称
- `country_code`: 国家代码（可选）
- `days`: 预报天数（1-5天）

**返回:** `ForecastData` 对象

##### get_weather_by_coordinates()

根据经纬度获取天气

```python
get_weather_by_coordinates(
    lat: float,
    lon: float
) -> WeatherData
```

**参数:**

- `lat`: 纬度
- `lon`: 经度

**返回:** `WeatherData` 对象

##### clear_cache()

清空缓存

```python
clear_cache() -> None
```

### WeatherData 类

天气数据模型，包含完整的天气信息。

#### 属性

- `city` (str): 城市名称
- `country` (str): 国家代码
- `condition` (WeatherCondition): 天气状况
- `description` (str): 天气描述
- `temperature` (float): 温度
- `feels_like` (float): 体感温度
- `temp_min` (float): 最低温度
- `temp_max` (float): 最高温度
- `pressure` (int): 气压
- `humidity` (int): 湿度
- `visibility` (Optional[int]): 可见度
- `wind_speed` (Optional[float]): 风速
- `wind_deg` (Optional[int]): 风向
- `clouds` (Optional[int]): 云量
- `timestamp` (datetime): 时间戳
- `sunrise` (Optional[datetime]): 日出时间
- `sunset` (Optional[datetime]): 日落时间

#### 方法

##### to_dict()

转换为字典

```python
to_dict() -> dict
```

##### format_summary()

格式化输出天气摘要

```python
format_summary() -> str
```

## 📝 使用示例

更多完整示例请查看 `examples/weather_examples.py`：

```bash
python examples/weather_examples.py
```

示例包括：

1. 基础天气查询
2. 多城市天气查询
3. 天气预报查询
4. 根据经纬度查询天气
5. 使用国家代码精确查询
6. 缓存机制演示
7. 数据导出示例

## 🧪 运行测试

```bash
python tests/test_weather_skill.py
```

或使用 pytest：

```bash
pip install pytest
pytest tests/
```

## 🏗️ 项目结构

```
demo_skills/
├── weather_skill/           # 天气技能模块
│   ├── __init__.py         # 模块初始化
│   ├── skill.py            # 核心技能类
│   ├── models.py           # 数据模型
│   ├── config.py           # 配置文件
│   └── exceptions.py       # 异常定义
├── examples/               # 使用示例
│   └── weather_examples.py
├── tests/                  # 测试文件
│   └── test_weather_skill.py
├── requirements.txt        # 项目依赖
└── README.md              # 项目文档
```

## ⚙️ 配置说明

### 环境变量

- `OPENWEATHER_API_KEY`: OpenWeatherMap API Key（必需）

### 配置项（config.py）

```python
# API 配置
API_KEY: 从环境变量读取
BASE_URL: "https://api.openweathermap.org/data/2.5"

# 默认配置
DEFAULT_UNITS: "metric"  # 摄氏度
DEFAULT_LANG: "zh_cn"    # 中文

# 请求配置
TIMEOUT: 10              # 请求超时（秒）
MAX_RETRIES: 3           # 最大重试次数

# 缓存配置
CACHE_ENABLED: True      # 启用缓存
CACHE_TTL: 1800         # 缓存有效期（30分钟）
```

## 🔧 高级用法

### 自定义配置

```python
from weather_skill import WeatherSkill
from weather_skill.config import WeatherConfig

# 修改配置
WeatherConfig.TIMEOUT = 15
WeatherConfig.CACHE_TTL = 3600  # 1小时

# 创建技能实例
skill = WeatherSkill(
    units="imperial",  # 使用华氏度
    lang="en"          # 英文
)
```

### 数据持久化

```python
import json

# 获取天气数据
weather = skill.get_current_weather("深圳")

# 导出为 JSON
json_data = json.dumps(weather.to_dict(), ensure_ascii=False, indent=2)

# 保存到文件
with open("weather.json", "w", encoding="utf-8") as f:
    f.write(json_data)
```

### 批量查询

```python
cities = ["北京", "上海", "广州", "深圳", "成都"]

weather_data = []
for city in cities:
    try:
        weather = skill.get_current_weather(city)
        weather_data.append(weather.to_dict())
    except Exception as e:
        print(f"查询 {city} 失败: {e}")

# 保存所有数据
import json
with open("all_weather.json", "w", encoding="utf-8") as f:
    json.dump(weather_data, f, ensure_ascii=False, indent=2)
```

## 🐛 常见问题

### 1. API Key 错误

**问题:** `APIKeyMissingError: 未配置 OpenWeatherMap API Key`

**解决方法:**

```bash
export OPENWEATHER_API_KEY='your_api_key_here'
```

### 2. 城市未找到

**问题:** `CityNotFoundError: 未找到城市`

**解决方法:**

- 检查城市名称拼写
- 尝试使用英文城市名
- 添加国家代码: `skill.get_current_weather("Shanghai", country_code="CN")`

### 3. 网络连接失败

**问题:** `APIConnectionError: 网络连接失败`

**解决方法:**

- 检查网络连接
- 检查防火墙设置
- 增加超时时间: `WeatherConfig.TIMEOUT = 30`

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📧 联系方式

如有问题或建议，请通过以下方式联系：

- GitHub Issues
- Email: <your-email@example.com>

---

**享受使用 Weather Skill! 🌈**
