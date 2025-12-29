"""
配置文件 - Weather Skill
"""

import os
from typing import Optional


class WeatherConfig:
    """天气服务配置"""
    
    # API 配置
    API_KEY: Optional[str] = os.getenv("OPENWEATHER_API_KEY", "")
    BASE_URL: str = "https://api.openweathermap.org/data/2.5"
    
    # 默认配置
    DEFAULT_UNITS: str = "metric"  # metric(摄氏度), imperial(华氏度), standard(开尔文)
    DEFAULT_LANG: str = "zh_cn"  # 中文
    
    # 请求配置
    TIMEOUT: int = 10  # 秒
    MAX_RETRIES: int = 3
    
    # 缓存配置
    CACHE_ENABLED: bool = True
    CACHE_TTL: int = 1800  # 30分钟
    
    @classmethod
    def validate(cls) -> bool:
        """验证配置是否完整"""
        if not cls.API_KEY:
            raise ValueError(
                "未配置 API Key。请设置环境变量 OPENWEATHER_API_KEY "
                "或访问 https://openweathermap.org/api 获取免费 API Key"
            )
        return True
