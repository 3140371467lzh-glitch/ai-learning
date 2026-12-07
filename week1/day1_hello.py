# ============================================================
# 第 1 天：用 Python 第一次调用大模型
# 运行方法：在终端输入  python day1_hello.py
# ============================================================

# ---------- 第 1 步：导入需要的工具（库） ----------
import os                        # os：Python 自带，用来读取"环境变量"
from dotenv import load_dotenv   # dotenv：把 .env 文件里的内容读进环境变量
from openai import OpenAI        # openai：调用大模型的官方库
                                 # （DeepSeek、智谱、通义都兼容这个格式）

# ---------- 第 2 步：读取 API Key ----------
# 为什么不把 Key 直接写在代码里？
# 因为代码会上传到 GitHub，别人看到你的 Key 就能花你的钱。
# 所以把 Key 单独放在 .env 文件里，并且 .env 不上传。
load_dotenv()

api_key = os.getenv("API_KEY")     # 你的密钥
base_url = os.getenv("BASE_URL")   # 大模型平台的网址
model = os.getenv("MODEL")         # 用哪个模型

# ---------- 第 3 步：创建一个"客户端" ----------
# 可以理解为：拿着钥匙(api_key)，知道去哪个地址(base_url)找大模型
client = OpenAI(api_key=api_key, base_url=base_url)

# ---------- 第 4 步：发消息给大模型 ----------
# messages 是一个列表，里面每条消息都有两个字段：
#   role（角色）："system" 给 AI 定人设，"user" 是你说的话
#   content（内容）：具体的文字
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "你是一个耐心的编程老师，回答简洁易懂。"},
        {"role": "user", "content": "用一句话告诉我，什么是大模型？"},
    ],
)

# ---------- 第 5 步：取出回答并打印 ----------
# 返回的 response 结构比较深，回答文字在这个位置：
answer = response.choices[0].message.content
print("AI 回答：", answer)
