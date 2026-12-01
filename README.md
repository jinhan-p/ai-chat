# ai-chat

一个跑在**本机**的命令行 AI 助手：多轮对话，模型用 [Ollama](https://ollama.com/) 在本机推理，**对话数据不出这台电脑**。

这是我 AI 学习路线里第一个真正推上 GitHub 的项目，用来打通「本地能跑 → 远程能看 → 别人能复现」的完整闭环。

## 它做了什么

- 命令行里和你聊天，输入 `exit` 退出
- 输入 `/clear` 清空对话历史，从零开始聊
- 每次请求都把**完整对话历史**发给模型，所以模型能记住上下文
- 只用 Python 标准库（`json` + `urllib`），**不需要 pip 装任何东西**

## 运行前提

1. 安装 [Ollama](https://ollama.com/download) 并启动（默认监听 `127.0.0.1:11434`）
2. 拉一个模型：

   ```bash
   ollama pull qwen2.5:7b
   ```

   想用小一点的模型，改 `chat.py` 顶部的 `MODEL` 就行（比如 `qwen2.5:3b`）。

## 运行

```bash
python chat.py
```

Windows 上也可以直接双击 `启动助手.bat`。

示例：

```
AI 助手 v0.1 ｜ 输入 exit 退出
你：用一句话解释什么是递归
AI：递归就是函数自己调用自己，把大问题拆成同样形式的小问题。
   （当前历史 3 条）
```

## 文件说明

| 文件 | 作用 |
| --- | --- |
| `chat.py` | 主程序：对话循环 + 调用 Ollama 接口 |
| `启动助手.bat` | Windows 一键启动 |
| `关卡地图.html` | 我 AI 学习路线的关卡图（本地打开看） |

## 核心代码思路

```python
body = {
    "model": MODEL,
    "messages": history,   # 关键：整段历史一起发，模型才有"记忆"
    "stream": False,
}
```

对话历史 `history` 是一个列表，每句话是 `{"role": "user"/"assistant"/"system", "content": "..."}`。
模型本身是无状态的，所谓"记忆"就是每次把历史全重发一遍。

## 后续想做的

- [ ] 流式输出（`"stream": True`，一个字一个字往外蹦）
- [ ] 把历史存成文件，重启还能接着聊
- [ ] 加一个简单的图形界面

## License

学习用途，随便看。
