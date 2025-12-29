"""
数据模型 - Weather Skill
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List
from enum import Enum


class WeatherCondition(Enum):
    """天气状况枚举"""
    CLEAR = "晴天"
    CLOUDS = "多云"
    RAIN = "雨天"
    DRIZZLE = "小雨"
    THUNDERSTORM = "雷暴"
    SNOW = "雪天"
    MIST = "薄雾"
    SMOKE = "烟雾"
    HAZE = "霾"
    DUST = "沙尘"
    FOG = "雾"
    SAND = "沙尘暴"
    ASH = "火山灰"
    SQUALL = "狂风"
    TORNADO = "龙卷风"
    UNKNOWN = "未知"
    
    @classmethod
    def from_code(cls, code: str) -> "WeatherCondition":
        """从天气代码获取天气状况"""
        mapping = {
            "Clear": cls.CLEAR,
            "Clouds": cls.CLOUDS,
            "Rain": cls.RAIN,
            "Drizzle": cls.DRIZZLE,
            "Thunderstorm": cls.THUNDERSTORM,
            "Snow": cls.SNOW,
            "Mist": cls.MIST,
            "Smoke": cls.SMOKE,
            "Haze": cls.HAZE,
            "Dust": cls.DUST,
            "Fog": cls.FOG,
            "Sand": cls.SAND,
            "Ash": cls.ASH,
            "Squall": cls.SQUALL,
            "Tornado": cls.TORNADO,
        }
        return mapping.get(code, cls.UNKNOWN)


@dataclass
class WeatherData:
    """天气数据模型"""
    
    # 基础信息
    city: str
    country: str
    
    # 天气状况
    condition: WeatherCondition
    description: str
    
    # 温度信息（摄氏度）
    temperature: float
    feels_like: float
    temp_min: float
    temp_max: float
    
    # 其他气象数据
    pressure: int  # 气压（hPa）
    humidity: int  # 湿度（%）
    visibility: Optional[int] = None  # 可见度（米）
    wind_speed: Optional[float] = None  # 风速（米/秒）
    wind_deg: Optional[int] = None  # 风向（度）
    clouds: Optional[int] = None  # 云量（%）
    
    # 时间信息
    timestamp: datetime = None
    sunrise: Optional[datetime] = None
    sunset: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            "city": self.city,
            "country": self.country,
            "condition": self.condition.value,
            "description": self.description,
            "temperature": self.temperature,
            "feels_like": self.feels_like,
            "temp_min": self.temp_min,
            "temp_max": self.temp_max,
            "pressure": self.pressure,
            "humidity": self.humidity,
            "visibility": self.visibility,
            "wind_speed": self.wind_speed,
            "wind_deg": self.wind_deg,
            "clouds": self.clouds,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
            "sunrise": self.sunrise.isoformat() if self.sunrise else None,
            "sunset": self.sunset.isoformat() if self.sunset else None,
        }
    
    def format_summary(self) -> str:
        """格式化输出天气摘要"""
        summary = f"""
🌍 城市: {self.city}, {self.country}
🌤️  天气: {self.condition.value} - {self.description}
🌡️  温度: {self.temperature}°C (体感 {self.feels_like}°C)
📊 温度范围: {self.temp_min}°C ~ {self.temp_max}°C
💧 湿度: {self.humidity}%
🎈 气压: {self.pressure} hPa
"""
        if self.wind_speed is not None:
            summary += f"💨 风速: {self.wind_speed} m/s\n"
        if self.clouds is not None:
            summary += f"☁️  云量: {self.clouds}%\n"
        if self.visibility is not None:
            summary += f"👁️  可见度: {self.visibility/1000:.1f} km\n"
        
        if self.sunrise and self.sunset:
            summary += f"🌅 日出: {self.sunrise.strftime('%H:%M')}\n"
            summary += f"🌇 日落: {self.sunset.strftime('%H:%M')}\n"
        
        summary += f"⏰ 更新时间: {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n"
        
        return summary.strip()


@dataclass
class ForecastData:
    """天气预报数据"""
    city: str
    country: str
    forecasts: List[WeatherData]
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            "city": self.city,
            "country": self.country,
            "forecasts": [f.to_dict() for f in self.forecasts]
        }
    
    def format_summary(self) -> str:
        """格式化输出预报摘要"""
        summary = f"\n📅 {self.city}, {self.country} 未来天气预报\n"
        summary += "=" * 50 + "\n"
        
        for forecast in self.forecasts:
            summary += f"\n{forecast.timestamp.strftime('%Y-%m-%d %H:%M')}\n"
            summary += f"  {forecast.condition.value} - {forecast.description}\n"
            summary += f"  温度: {forecast.temperature}°C (体感 {forecast.feels_like}°C)\n"
            summary += f"  湿度: {forecast.humidity}% | 风速: {forecast.wind_speed} m/s\n"
        
        return summary
