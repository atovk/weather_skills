import os
import sys
from typing import Optional
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

# 将项目根目录添加到 path 以便导入 weather_skill
# 假设在 Docker 中，代码会被复制到 /app，且 weather_skill 在 /app/weather_skill
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append("/app") 

try:
    from weather_skill import WeatherSkill
    from weather_skill.exceptions import CityNotFoundError, APIKeyMissingError
except ImportError:
    # 本地调试时的回退路径
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from weather_skill import WeatherSkill
    from weather_skill.exceptions import CityNotFoundError, APIKeyMissingError

app = FastAPI(
    title="Weather Skill Service",
    description="A microservice for weather information",
    version="1.0.0"
)

# 全局 Skill 实例
skill: Optional[WeatherSkill] = None

@app.on_event("startup")
async def startup_event():
    global skill
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        print("⚠️ WARNING: OPENWEATHER_API_KEY environment variable is not set.")
    
    # 初始化 skill
    skill = WeatherSkill(api_key=api_key)

@app.get("/health")
def health_check():
    """健康检查接口"""
    return {"status": "healthy", "service": "weather-skill"}

@app.get("/weather/current")
def get_current_weather(city: str = Query(..., description="城市名称，例如: Beijing")):
    """获取实时天气"""
    if not skill:
        raise HTTPException(status_code=503, detail="Service not initialized")
    
    try:
        weather = skill.get_current_weather(city)
        return weather.to_dict()
    except CityNotFoundError:
        raise HTTPException(status_code=404, detail=f"City '{city}' not found")
    except APIKeyMissingError:
        raise HTTPException(status_code=500, detail="Server configuration error: API Key missing")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/weather/forecast")
def get_forecast(city: str = Query(..., description="城市名称"), days: int = Query(3, ge=1, le=5)):
    """获取天气预报"""
    if not skill:
        raise HTTPException(status_code=503, detail="Service not initialized")
        
    try:
        forecast = skill.get_forecast(city, days=days)
        # ForecastData 需要实现 to_dict 方法，或者这里手动转换
        # 假设 ForecastData 没有 to_dict，我们手动构建返回
        if hasattr(forecast, 'to_dict'):
            return forecast.to_dict()
        else:
            # 简单的回退处理
            return {
                "city": forecast.city,
                "country": forecast.country,
                "forecasts": [f.to_dict() for f in forecast.forecasts]
            }
    except CityNotFoundError:
        raise HTTPException(status_code=404, detail=f"City '{city}' not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
