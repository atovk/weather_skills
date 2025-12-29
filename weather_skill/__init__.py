"""
Weather Skill - 天气查询技能模块
提供完整的天气查询功能
"""

from .skill import WeatherSkill
from .models import WeatherData, WeatherCondition, ForecastData

__version__ = "1.0.0"
__all__ = ["WeatherSkill", "WeatherData", "WeatherCondition", "ForecastData"]
