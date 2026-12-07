# ============================================================
# 第 3 课：多轮对话（填空练习）
# 运行方法：.\.venv\Scripts\python.exe day3_chat.py
#
# 你的任务：把下面所有 ______ 换成正确的代码，一共 5 处。
# 提示都写在 ______ 上面的注释里。
# ============================================================

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))
model = os.getenv("MODEL")

# 【关键】大模型本身没有记忆，每次请求都是"失忆"状态。
# 想让它记住聊过什么，就得把整段聊天记录每次都一起发给它。
# 所以聊天记录 messages 要放在循环【外面】，这样每一轮都能往里追加，不会被清空。
messages = [
    {"role": "system", "content": "你是一个耐心的编程老师，回答简洁易懂。"},
]

print("开始聊天吧！输入 exit 退出。")

# 填空 1：写一个永远不会自己停下来的循环
while True:
    question = input("\n你：")

    # 填空 2：如果用户输入的是 "exit"，就跳出循环
    # 提示：if 判断 + 一个能跳出循环的关键字
    if question=="exit":
        break

    # 填空 3：把用户这句话加到聊天记录里
    # 提示：列表用 .append() 往末尾加东西；格式参考上面 system 那条
    messages.append({"role": "user", "content": question})

    stream = client.chat.completions.create(
        model=model,
        messages=messages,     # 注意：这里发的是【整个】聊天记录
        stream=True,
    )

    print("AI：", end="")
    full_answer = ""           # 准备一个空字符串，用来拼接完整的回答
    for chunk in stream:
        piece = chunk.choices[0].delta.content
        if piece:
            print(piece, end="", flush=True)
            # 填空 4：把这一小块文字拼接到 full_answer 后面
            # 提示：字符串可以用 += 拼接
            full_answer += piece


    # 填空 5：把 AI 的完整回答也加进聊天记录，下一轮它才能"记得"自己说过什么
    # 提示：AI 的角色叫 "assistant"
    messages.append({"role": "assistant", "content": full_answer}
)

print("再见！")
