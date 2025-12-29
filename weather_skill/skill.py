"""
核心技能类 - Weather Skill
"""

import logging
import requests
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from .config import WeatherConfig
from .models import WeatherData, WeatherCondition, ForecastData
from .exceptions import (
    APIKeyMissingError,
    CityNotFoundError,
    APIConnectionError,
    APIResponseError,
)


# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class WeatherSkill:
    """
    天气查询技能类
    
    功能:
    - 查询实时天气
    - 查询天气预报
    - 支持多城市查询
    - 支持缓存机制
    
    使用示例:
        skill = WeatherSkill(api_key="your_api_key")
        weather = skill.get_current_weather("北京")
        print(weather.format_summary())
    """
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        units: str = "metric",
        lang: str = "zh_cn",
        cache_enabled: bool = True
    ):
        """
        初始化天气技能
        
        Args:
            api_key: OpenWeatherMap API Key
            units: 温度单位 (metric/imperial/standard)
            lang: 语言设置
            cache_enabled: 是否启用缓存
        """
        self.api_key = api_key or WeatherConfig.API_KEY
        self.base_url = WeatherConfig.BASE_URL
        self.units = units
        self.lang = lang
        self.cache_enabled = cache_enabled
        self._cache: Dict[str, tuple[WeatherData, datetime]] = {}
        
        if not self.api_key:
            raise APIKeyMissingError()
        
        logger.info(f"WeatherSkill 初始化成功，单位: {units}, 语言: {lang}")
    
    def get_current_weather(
        self,
        city: str,
        country_code: Optional[str] = None,
        use_cache: bool = True
    ) -> WeatherData:
        """
        获取当前天气
        
        Args:
            city: 城市名称
            country_code: 国家代码（可选，如: CN, US）
            use_cache: 是否使用缓存
            
        Returns:
            WeatherData: 天气数据对象
            
        Raises:
            CityNotFoundError: 城市未找到
            APIConnectionError: API 连接失败
            APIResponseError: API 响应错误
        """
        # 构建查询字符串
        location = f"{city},{country_code}" if country_code else city
        
        # 检查缓存
        if use_cache and self.cache_enabled:
            cached_data = self._get_from_cache(location)
            if cached_data:
                logger.info(f"从缓存获取天气数据: {location}")
                return cached_data
        
        # 构建 API 请求
        url = f"{self.base_url}/weather"
        params = {
            "q": location,
            "appid": self.api_key,
            "units": self.units,
            "lang": self.lang
        }
        
        logger.info(f"请求天气数据: {location}")
        
        try:
            response = requests.get(
                url,
                params=params,
                timeout=WeatherConfig.TIMEOUT
            )
            
            # 处理错误状态码
            if response.status_code == 404:
                raise CityNotFoundError(city)
            elif response.status_code != 200:
                raise APIResponseError(
                    response.status_code,
                    response.json().get("message", "未知错误")
                )
            
            # 解析响应
            data = response.json()
            weather_data = self._parse_weather_data(data)
            
            # 存入缓存
            if self.cache_enabled:
                self._save_to_cache(location, weather_data)
            
            logger.info(f"成功获取天气数据: {location}")
            return weather_data
            
        except requests.exceptions.Timeout:
            raise APIConnectionError("请求超时")
        except requests.exceptions.ConnectionError:
            raise APIConnectionError("网络连接失败")
        except requests.exceptions.RequestException as e:
            raise APIConnectionError(str(e))
    
    def get_forecast(
        self,
        city: str,
        country_code: Optional[str] = None,
        days: int = 5
    ) -> ForecastData:
        """
        获取天气预报
        
        Args:
            city: 城市名称
            country_code: 国家代码（可选）
            days: 预报天数（1-5天）
            
        Returns:
            ForecastData: 预报数据对象
        """
        location = f"{city},{country_code}" if country_code else city
        
        url = f"{self.base_url}/forecast"
        params = {
            "q": location,
            "appid": self.api_key,
            "units": self.units,
            "lang": self.lang,
            "cnt": min(days * 8, 40)  # 每天8个时间点，最多40个
        }
        
        logger.info(f"请求天气预报: {location}, {days}天")
        
        try:
            response = requests.get(
                url,
                params=params,
                timeout=WeatherConfig.TIMEOUT
            )
            
            if response.status_code == 404:
                raise CityNotFoundError(city)
            elif response.status_code != 200:
                raise APIResponseError(
                    response.status_code,
                    response.json().get("message", "未知错误")
                )
            
            data = response.json()
            forecast_data = self._parse_forecast_data(data)
            
            logger.info(f"成功获取预报数据: {location}")
            return forecast_data
            
        except requests.exceptions.RequestException as e:
            raise APIConnectionError(str(e))
    
    def get_weather_by_coordinates(
        self,
        lat: float,
        lon: float
    ) -> WeatherData:
        """
        根据经纬度获取天气
        
        Args:
            lat: 纬度
            lon: 经度
            
        Returns:
            WeatherData: 天气数据对象
        """
        url = f"{self.base_url}/weather"
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": self.units,
            "lang": self.lang
        }
        
        logger.info(f"请求天气数据: 经度{lon}, 纬度{lat}")
        
        try:
            response = requests.get(
                url,
                params=params,
                timeout=WeatherConfig.TIMEOUT
            )
            
            if response.status_code != 200:
                raise APIResponseError(
                    response.status_code,
                    response.json().get("message", "未知错误")
                )
            
            data = response.json()
            return self._parse_weather_data(data)
            
        except requests.exceptions.RequestException as e:
            raise APIConnectionError(str(e))
    
    def clear_cache(self):
        """清空缓存"""
        self._cache.clear()
        logger.info("缓存已清空")
    
    def _parse_weather_data(self, data: Dict[str, Any]) -> WeatherData:
        """解析 API 返回的天气数据"""
        return WeatherData(
            city=data["name"],
            country=data["sys"]["country"],
            condition=WeatherCondition.from_code(data["weather"][0]["main"]),
            description=data["weather"][0]["description"],
            temperature=round(data["main"]["temp"], 1),
            feels_like=round(data["main"]["feels_like"], 1),
            temp_min=round(data["main"]["temp_min"], 1),
            temp_max=round(data["main"]["temp_max"], 1),
            pressure=data["main"]["pressure"],
            humidity=data["main"]["humidity"],
            visibility=data.get("visibility"),
            wind_speed=data.get("wind", {}).get("speed"),
            wind_deg=data.get("wind", {}).get("deg"),
            clouds=data.get("clouds", {}).get("all"),
            timestamp=datetime.fromtimestamp(data["dt"]),
            sunrise=datetime.fromtimestamp(data["sys"]["sunrise"]),
            sunset=datetime.fromtimestamp(data["sys"]["sunset"]),
        )
    
    def _parse_forecast_data(self, data: Dict[str, Any]) -> ForecastData:
        """解析预报数据"""
        forecasts = []
        for item in data["list"]:
            weather = WeatherData(
                city=data["city"]["name"],
                country=data["city"]["country"],
                condition=WeatherCondition.from_code(item["weather"][0]["main"]),
                description=item["weather"][0]["description"],
                temperature=round(item["main"]["temp"], 1),
                feels_like=round(item["main"]["feels_like"], 1),
                temp_min=round(item["main"]["temp_min"], 1),
                temp_max=round(item["main"]["temp_max"], 1),
                pressure=item["main"]["pressure"],
                humidity=item["main"]["humidity"],
                visibility=item.get("visibility"),
                wind_speed=item.get("wind", {}).get("speed"),
                wind_deg=item.get("wind", {}).get("deg"),
                clouds=item.get("clouds", {}).get("all"),
                timestamp=datetime.fromtimestamp(item["dt"]),
            )
            forecasts.append(weather)
        
        return ForecastData(
            city=data["city"]["name"],
            country=data["city"]["country"],
            forecasts=forecasts
        )
    
    def _get_from_cache(self, key: str) -> Optional[WeatherData]:
        """从缓存获取数据"""
        if key in self._cache:
            data, timestamp = self._cache[key]
            if datetime.now() - timestamp < timedelta(seconds=WeatherConfig.CACHE_TTL):
                return data
            else:
                # 缓存过期，删除
                del self._cache[key]
        return None
    
    def _save_to_cache(self, key: str, data: WeatherData):
        """保存到缓存"""
        self._cache[key] = (data, datetime.now())
