# chat.py —— 我的第一个 AI 助手 v0.1
# 功能：命令行多轮对话，模型跑在本机 Ollama 上（数据不出电脑）
# 只用了 Python 自带库，不用装任何东西

import json
import urllib.request

MODEL = "qwen2.5:7b"                          # 本机已有的模型
URL = "http://127.0.0.1:11434/api/chat"       # Ollama 的服务地址


def ask(history):
    """把【整段对话历史】发给模型，拿回它的回答"""

    # 1) 把 Python 字典打包成 JSON —— 相当于给服务器写信
    body = {
        "model": MODEL,
        "messages": history,   # 关键：每次都把历史全发过去，模型才有"记忆"
        "stream": False,       # False = 等它说完一次性给我
    }
    data = json.dumps(body).encode("utf-8")

    # 2) 发出 HTTP POST 请求（跟浏览器访问网页是同一件事）
    req = urllib.request.Request(
        URL,
        data=data,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        result = json.loads(resp.read().decode("utf-8"))

    # 3) 回信是一个字典，回答藏在 ["message"]["content"] 里
    return result["message"]["content"]


def main():
    # 对话历史：一个列表，每句话是一个字典 {"role": ..., "content": ...}
    history = [
        {"role": "system", "content": "你是一个简洁的中文助手，回答控制在三句话以内。"}
    ]

    print("AI 助手 v0.1 ｜ 输入 /clear 清空对话，输入 exit 退出")
    while True:
        user_input = input("你：").strip()
        if user_input == "" or user_input == "exit":
            break

        # 新功能：/clear 把历史清空，只留下最初的那句 system 设定
        if user_input == "/clear":
            history = [history[0]]
            print("（已清空对话历史）")
            continue

        history.append({"role": "user", "content": user_input})   # 记住我问了什么
        reply = ask(history)                                      # 问模型
        history.append({"role": "assistant", "content": reply})   # 记住它答了什么
        print("AI：" + reply)
        print("   （当前历史 %d 条）" % len(history))


if __name__ == "__main__":
    main()
