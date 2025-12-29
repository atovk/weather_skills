#!/usr/bin/env python3
"""
Weather Skill 完整演示
展示所有功能，包括真实 API 调用和模拟数据
"""

import os
import sys
from weather_skill import WeatherSkill, WeatherData, WeatherCondition, ForecastData
from weather_skill.exceptions import APIResponseError
from datetime import datetime, timedelta

def run_demo():
    print("=" * 80)
    print("🌦️  Weather Skill 完整功能演示".center(80))
    print("=" * 80)

    # 检查 API Key
    api_key = os.getenv('OPENWEATHER_API_KEY')
    use_mock = False
    
    if api_key:
        print(f"\n✅ 检测到 API Key: {api_key[:4]}****{api_key[-4:]}")
        
        # 尝试真实 API 调用
        print("\n【真实 API 调用测试】")
        print("-" * 80)
        
        try:
            skill = WeatherSkill()
            
            # 测试北京天气
            print("正在查询北京天气...")
            weather = skill.get_current_weather("Beijing")
            print(f"✅ API 调用成功！")
            print(weather.format_summary())
            
            # 如果成功，继续测试其他功能
            print("\n🔮 查询天气预报（上海）：")
            forecast = skill.get_forecast("Shanghai", days=3)
            print(forecast.format_summary())
            
        except APIResponseError as e:
            if e.status_code == 401:
                print(f"\n❌ API Key 无效 (401 Unauthorized)")
                print("💡 提示: 如果这是新生成的 Key，OpenWeatherMap 需要 10-60 分钟才能激活。")
                print("💡 暂时切换到模拟数据演示模式...")
                use_mock = True
            else:
                print(f"\n❌ API 调用失败: {e}")
                use_mock = True
        except Exception as e:
            print(f"\n❌ 发生错误: {e}")
            use_mock = True
    else:
        print("\n⚠️  未检测到 OPENWEATHER_API_KEY 环境变量")
        use_mock = True

    if use_mock:
        show_mock_data()

def show_mock_data():
    print("\n" + "=" * 80)
    print("📊 使用模拟数据展示 Weather Skill 功能".center(80))
    print("=" * 80)

    # 1. 创建各种天气状况
    print("\n【1】不同天气状况展示")
    print("-" * 80)

    weather_samples = [
        ("北京", WeatherCondition.CLEAR, "晴朗", 15.0, 45, 3.5),
        ("上海", WeatherCondition.RAIN, "中雨", 12.0, 85, 5.2),
        ("广州", WeatherCondition.CLOUDS, "多云", 22.0, 70, 2.8),
        ("深圳", WeatherCondition.THUNDERSTORM, "雷阵雨", 25.0, 90, 6.5),
    ]

    print(f"{'城市':<8} | {'天气状况':<8} | {'温度':<8} | {'湿度':<4} | {'风速'}")
    print("-" * 60)
    for city, condition, desc, temp, humidity, wind in weather_samples:
        weather = WeatherData(
            city=city,
            country="CN",
            condition=condition,
            description=desc,
            temperature=temp,
            feels_like=temp - 1.5,
            temp_min=temp - 3,
            temp_max=temp + 2,
            pressure=1013,
            humidity=humidity,
            wind_speed=wind
        )
        print(f"{city:<8} | {condition.value:<8} | {temp:<5.1f}°C  | {humidity:<3d}% | {wind} m/s")

    # 2. 完整天气数据展示
    print("\n【2】完整天气数据示例（北京）")
    print("-" * 80)

    beijing_weather = WeatherData(
        city="北京",
        country="CN",
        condition=WeatherCondition.CLEAR,
        description="万里无云",
        temperature=15.5,
        feels_like=14.2,
        temp_min=12.0,
        temp_max=18.0,
        pressure=1015,
        humidity=45,
        visibility=10000,
        wind_speed=3.5,
        wind_deg=180,
        clouds=10,
        sunrise=datetime(2025, 12, 29, 7, 30),
        sunset=datetime(2025, 12, 29, 17, 15)
    )

    print(beijing_weather.format_summary())

    print("\n" + "=" * 80)
    print("🎉 演示完成".center(80))
    print("=" * 80)

if __name__ == "__main__":
    run_demo()
