import gradio as gr
from langchain_community.chat_models import ChatTongyi

knowledge = """
公司上班时间：9:00-18:00
请假需要提前1天申请
试用期没有年假
"""

def chat(message, history):
    prompt = f"""你是企业助手，仅根据以下内容回答：
{knowledge}

用户问题：{message}
"""
    llm = ChatTongyi(
        model_name="qwen-turbo",
        dashscope_api_key="sk-"
    )
    response = llm.invoke(prompt)
    return response.content

demo = gr.ChatInterface(
    fn=chat,
    title="简化版企业知识库问答",
    description="固定知识库，无幻觉问答"
)

if __name__ == "__main__":
    demo.launch()
