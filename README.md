# 聊天机器人

调用大模型 API 的命令行对话工具。

## 运行

```bash   ”“bash
export LLM_API_KEY="***"   export LLM_API_KEY="***"
python chatbot.py
输入 quit 退出。

支持的 API 服务商
服务商	BASE_URL	MODEL
DeepSeek	https://api.deepseek.com	deepseek-chat
通义千问	https://dashscope.aliyuncs.com/compatible-mode/v1	qwen-plus
核心代码
openai SDK 调用 Chat Completions API
os.getenv() 读取环境变量，密钥不硬编码
messages 列表维护多轮对话上下文
