# -*- coding: utf-8 -*-
import requests

API_KEY = "sk-IEVxGqzjVB8VpipX2677D13499Eb407eAd3f0d71Ea9bD57f"

models = ["gpt-image-1", "gpt-image-2", "dall-e-3", "dall-e-2"]
endpoints = [
    ("https://n.lconai.com/v1/images/generations", "n.lconai.com v1"),
    ("https://s.lconai.com/v1/images/generations", "s.lconai.com v1"),
    ("https://n.lconai.com/v2/images/generations", "n.lconai.com v2"),
    ("https://s.lconai.com/v2/images/generations", "s.lconai.com v2"),
]

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json; charset=utf-8"
}

for endpoint_url, endpoint_name in endpoints:
    print(f"\n{'='*60}")
    print(f"端点: {endpoint_name}")
    print(f"{'='*60}")

    for model in models:
        print(f"\n--- 测试模型: {model} ---")

        data = {
            "model": model,
            "prompt": "A beautiful princess dancing on snowy mountain",
            "n": 1,
            "size": "1024x1024"
        }

        try:
            response = requests.post(endpoint_url, headers=headers, json=data, timeout=30)
            content_type = response.headers.get('content-type', 'unknown')

            if 'application/json' in content_type:
                result = response.json()
                if 'error' in result:
                    print(f"  错误: {result['error'].get('message', result['error'])}")
                elif 'data' in result and len(result['data']) > 0:
                    url = result['data'][0].get('url', 'No URL')
                    print(f"  成功! 图片URL: {url}")
                    break
            else:
                print(f"  返回HTML页面 (非API响应)")

        except Exception as e:
            print(f"  异常: {e}")
