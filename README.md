# AI 应用开发学习记录

从零开始学习大模型应用开发的代码仓库。

## 学习进度

- [x] **Week 1**：用 Python 调用大模型、流式输出、终端多轮对话（`week1/`）
- [ ] **Week 2**：Streamlit 网页聊天界面 + 上传文档总结
- [ ] **Week 3**：RAG 知识库问答入门（Chroma + LangChain）
- [ ] **Week 4**：FastAPI 后端接口 + 力扣刷题起步

## 快速运行（Week 1）

```powershell
cd week1
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env   # 然后在 .env 里填入自己的 API Key
.\.venv\Scripts\python.exe day3_chat.py
```
