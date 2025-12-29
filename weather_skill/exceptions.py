"""
异常处理 - Weather Skill
"""


class WeatherSkillException(Exception):
    """Weather Skill 基础异常"""
    pass


class APIKeyMissingError(WeatherSkillException):
    """API Key 缺失错误"""
    def __init__(self):
        super().__init__(
            "未配置 OpenWeatherMap API Key。"
            "请设置环境变量 OPENWEATHER_API_KEY 或访问 "
            "https://openweathermap.org/api 获取免费 API Key"
        )


class CityNotFoundError(WeatherSkillException):
    """城市未找到错误"""
    def __init__(self, city: str):
        super().__init__(f"未找到城市: {city}")
        self.city = city


class APIConnectionError(WeatherSkillException):
    """API 连接错误"""
    def __init__(self, message: str):
        super().__init__(f"API 连接失败: {message}")


class APIResponseError(WeatherSkillException):
    """API 响应错误"""
    def __init__(self, status_code: int, message: str):
        super().__init__(f"API 返回错误 [{status_code}]: {message}")
        self.status_code = status_code
