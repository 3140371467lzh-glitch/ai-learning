# ============================================================
# 第 2 课：流式输出（打字机效果）
# 运行方法：.\.venv\Scripts\python.exe day2_stream.py
# ============================================================
# 和 day1_hello.py 相比，只改了两处，都用 【新】 标出来了。
#
# 为什么要用流式？
#   普通模式：大模型把整段回答全写完，才一次性发给你 → 你要干等好几秒
#   流式模式：大模型每写出几个字，就马上发给你一小块 → 你立刻能看到内容
#   ChatGPT、豆包这些网页聊天，都是用流式做出打字机效果的。
# ============================================================

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))
model = os.getenv("MODEL")

# input() 会让程序停下来，等你在终端里输入文字后按回车
question = input("你想问什么：")

# 【新 1】加上 stream=True，告诉大模型：边想边发给我
stream = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "你是一个耐心的编程老师，回答简洁易懂。"},
        {"role": "user", "content": question},
    ],
    stream=True,
)

print("AI 回答：", end="")

# 【新 2】这时候拿到的不是完整回答，而是一块一块的"碎片"(chunk)
# 用 for 循环，来一块就处理一块
for chunk in stream:
    # 每块碎片里的文字放在 delta.content 里
    # （delta 是"增量"的意思，也就是"新增的那一点点"）
    piece = chunk.choices[0].delta.content

    # 有的碎片是空的（比如最后一块只是"结束"信号），要跳过
    if piece:
        # end=""     ：打印完不换行，下一块接着在后面打印
        # flush=True ：马上显示到屏幕上，不要攒着一起显示
        print(piece, flush=True)

print()  # 全部打印完后换一行
