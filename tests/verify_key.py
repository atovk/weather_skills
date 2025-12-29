import requests
import os
import sys

def verify_api_key(api_key):
    print(f"正在验证 API Key: {api_key}")
    
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": "Beijing",
        "appid": api_key,
        "units": "metric"
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API Key 有效！")
            print(f"当前北京天气: {data['weather'][0]['description']}, 温度: {data['main']['temp']}°C")
            return True
        elif response.status_code == 401:
            print("❌ API Key 无效 (401 Unauthorized)")
            print("可能原因：")
            print("1. Key 确实错误")
            print("2. Key 是新生成的，OpenWeatherMap 需要 10-30 分钟激活")
            print(f"API 返回消息: {response.text}")
            return False
        else:
            print(f"❌ 请求失败: {response.status_code}")
            print(response.text)
            return False
            
    except Exception as e:
        print(f"❌ 连接错误: {e}")
        return False

if __name__ == "__main__":
    key = "88a956380d12eb09abd65865d76f3f4a"
    verify_api_key(key)
