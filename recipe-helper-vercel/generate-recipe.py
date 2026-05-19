"""
智能菜谱助手 - Vercel 版后端
Vercel 把这个文件当作 Serverless Function（无服务器函数）运行
访问 /api/generate-recipe 时，这个文件会被自动调用
"""

from flask import Flask, request, jsonify
from openai import OpenAI
import os

# 从环境变量读取 API Key（在 Vercel 控制台设置）
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com"
)

app = Flask(__name__)


@app.route('/api/generate-recipe', methods=['POST'])
def generate_recipe():
    try:
        data = request.json
        ingredients = data.get('ingredients', '')
        taste = data.get('taste', '不限')
        people = data.get('people', '2')
        time_limit = data.get('time', '不限')

        if not ingredients:
            return jsonify({'success': False, 'error': '请提供食材'}), 400

        prompt = f"""你是一位经验丰富的家常菜厨师。请根据以下条件，推荐一道菜并给出详细做法：

【现有食材】{ingredients}
【口味偏好】{taste}
【用餐人数】{people} 人
【烹饪时间】{time_limit}

请严格按照以下 Markdown 格式输出，不要有任何额外说明：

## 🍽️ 菜名

> 一句话介绍这道菜的特色

### 📋 所需食材
- 食材1：用量
- 食材2：用量
（用户已有的食材优先使用，需要补充的食材请标注"需购买"）

### 👨‍🍳 制作步骤
1. 第一步...
2. 第二步...
3. ...

### 💡 小贴士
- 关键技巧或注意事项

### ⏱️ 预计用时
约 X 分钟"""

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一位温暖、专业的家常菜厨师助手。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_tokens=1500
        )

        recipe = response.choices[0].message.content
        return jsonify({'success': True, 'recipe': recipe})

    except Exception as e:
        print(f"出错了：{e}")
        return jsonify({'success': False, 'error': str(e)}), 500


# Vercel 入口点（必须叫 app）
if __name__ == '__main__':
    app.run()
