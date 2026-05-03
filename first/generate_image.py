import requests
import json

API_KEY = "你的API_KEY"  # 替换为你的API Key
BASE_URL = "https://n.lconai.com/v2"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

data = {
    "model": "gpt-image-1",
    "prompt": "A beautiful princess dancing gracefully on a high snowy mountain slope, with freezing winds blowing strongly, her long silver hair flowing in the wind, wearing a magnificent flowing dress, surrounded by blizzard and snowflakes, cinematic lighting, dramatic atmosphere",
    "n": 1,
    "size": "1024x1024"
}

try:
    response = requests.post(
        f"{BASE_URL}/images/generations",
        headers=headers,
        json=data
    )
    
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
    
    if response.status_code == 200:
        result = response.json()
        print("\n图片URL:", result['data'][0]['url'])
    else:
        print(f"\n请求失败: {response.text}")
        
except Exception as e:
    print(f"发生错误: {e}")
