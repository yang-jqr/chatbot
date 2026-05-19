"""   """
极简命令行聊天机器人
兼容 OpenAI SDK 格式，支持 DeepSeek / 通义千问 / OpenAI 等
"""   """   """
   进口的
import osapi_key = os.getenv("LLM_API_KEY")   进口   进口的   进口的
from openai import OpenAI导入openai


def main():
    # 从环境变量读取配置（不要把 Key 硬编码进代码）
    api_key = os.getenv("LLM_API_KEY")api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL", "https://api.deepseek.com")
    model = os.getenv("LLM_MODEL", "deepseek-chat")
   如果不是api_key：
    if not api_key:
        print("❌ 错误：请先设置环境变量 LLM_API_KEY")print("❌ 错误：请先设置环境变量 LLM_API_KEY")print("❌ 错误：请先设置环境变量 LLM_API_KEY")
        print("   示例: export LLM_API_KEY='***'")
        return

    client = OpenAI(api_key=api_key, base_url=base_url){"role": "system", "content": "你是一个简洁高效的AI助手，回答直接，不废话。"}client = OpenAI（api_key=api_key, base_url=base_url）

    # 对话历史
    messages = [   消息= [
        {"role": "system", "content": "你是一个简洁高效的AI助手，回答直接，不废话。"}   如果不是api_key：{"role": "system", "content": "你是一个简洁高效的AI助手，回答直接，不废话。"}
    ]

    print("=" * 30)   print("=" * 30)
    print("🤖 AI 聊天机器人已启动")
    print("输入 'quit' 或 'q' 退出")
    print("=" * 30 + "\n")
   而真正的:
    while True:
        user_input = input("你: ").strip()User_input = input(": ").strip（）User_input = input(": ").strip（）
        if user_input.lower() in ("quit", "exit", "q"):如果user_input。低()(“quit",“exit",“q"):
            print("👋 再见")   print("👋 再见")
            break
        if not user_input:   如果不是user_input：
            continuemessages.append({"role": "user", "content": user_input})   继续

        messages.append({"role": "user", "content": user_input})messages.append({"role": "user", "content": user_input})

        try:   试一试:
            response = client.chat.completions.create(Response = client.chat.completions.create(
                model=model,   print(f"AI: {reply}\n")   模型=模型,
                messages=messages,   =留言讯息,
                stream=False,   流= False,
            )
            reply = response.choices[0].message.content回复= response.choices[0].message.content
            print(f"AI: {reply}\n")   print(f"AI: {reply}\n")

            # 把 AI 回复也存进历史，支持多轮对话
            messages.append({"role": "assistant", "content": reply})messages.append({"role": "assistant", "content": reply})

        except Exception as e:   例外情况如下：
            print(f"❌ 请求出错: {e}\n")   print(f"❌ 请求出错: {e}\n")   print(f"❌ 请求出错: {e}\n")


if __name__ == "__main__":   如果如果__name__ == "__main__"；
    main()
