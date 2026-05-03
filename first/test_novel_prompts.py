# -*- coding: utf-8 -*-
import requests
import json
import re

API_KEY = "sk-IEVxGqzjVB8VpipX2677D13499Eb407eAd3f0d71Ea9bD57f"
BASE_URL = "https://n.lconai.com/v1"

def refine_novel_to_video_prompts(novel_text, num_scenes=5):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json; charset=utf-8"
    }

    refine_prompt = f"""请将以下小说内容精炼成{num_scenes}个视频场景描述。

要求：
1. 每个场景描述控制在50字以内
2. 提取核心画面、人物动作、环境氛围
3. 输出格式：场景1|场景2|场景3...
4. 只输出场景描述，不要其他说明

小说内容：
{novel_text}

输出："""

    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "user", "content": refine_prompt}
        ],
        "max_tokens": 1000,
        "temperature": 0.7
    }

    try:
        response = requests.post(
            f"{BASE_URL}/chat/completions",
            headers=headers,
            json=data,
            timeout=60
        )

        if response.status_code == 200:
            result = response.json()
            refined_text = result['choices'][0]['message']['content']
            scenes = [s.strip() for s in refined_text.split('|') if s.strip()]
            return scenes
        else:
            print(f"API错误: {response.status_code} - {response.text}")
            return None

    except Exception as e:
        print(f"发生错误: {e}")
        return None


def generate_video_prompts(scene_descriptions):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json; charset=utf-8"
    }

    prompt = f"""将以下场景描述转换成专业的AI视频生成提示词。

要求：
1. 每个提示词包含：主体、动作、环境、光线、风格
2. 使用英文
3. 每个提示词后标注推荐时长（如：5s）
4. 输出JSON数组格式

场景描述：
{chr(10).join([f"{i+1}. {s}" for i, s in enumerate(scene_descriptions)])}

输出JSON格式："""

    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 2000,
        "temperature": 0.8
    }

    try:
        response = requests.post(
            f"{BASE_URL}/chat/completions",
            headers=headers,
            json=data,
            timeout=60
        )

        if response.status_code == 200:
            result = response.json()
            content = result['choices'][0]['message']['content']
            json_match = re.search(r'\[.*\]', content, re.DOTALL)
            if json_match:
                prompts = json.loads(json_match.group())
                return prompts
            return content
        else:
            print(f"API错误: {response.status_code} - {response.text}")
            return None

    except Exception as e:
        print(f"发生错误: {e}")
        return None


def main():
    print("=" * 60)
    print("小说精炼 - 视频提示词生成工具")
    print("=" * 60)

    test_novel = """漫天寒风刺骨，高高的山坡上，公主翩翩起舞。
她的身影在风雪中若隐若现，如同冰雪中绽放的花朵。
银白的长发随风飘扬，绚丽的裙摆在寒风中绽放。
远处传来悠扬的笛声，与风声交织成一首冬日的赞歌。"""

    print("\n测试小说内容：")
    print("-" * 60)
    print(test_novel)

    print("\n" + "=" * 60)
    print("正在精炼小说内容...")
    print("=" * 60)

    scenes = refine_novel_to_video_prompts(test_novel, num_scenes=5)

    if scenes:
        print("\n精炼后的场景：")
        print("-" * 60)
        for i, scene in enumerate(scenes, 1):
            print(f"场景{i}: {scene}")

        print("\n" + "=" * 60)
        print("正在生成视频提示词...")
        print("=" * 60)

        video_prompts = generate_video_prompts(scenes)

        if video_prompts:
            print("\n生成的视频提示词：")
            print("-" * 60)
            if isinstance(video_prompts, list):
                for i, p in enumerate(video_prompts, 1):
                    if isinstance(p, dict):
                        print(f"\n场景{i}提示词 ({p.get('duration', '5s')}):")
                        print(f"  {p.get('prompt', str(p))}")
                    else:
                        print(f"\n场景{i}: {p}")
            else:
                print(video_prompts)

            print("\n" + "=" * 60)
            print("提示词生成完成！")
            print("=" * 60)
    else:
        print("精炼失败，请检查API Key和网络连接")


if __name__ == "__main__":
    main()
