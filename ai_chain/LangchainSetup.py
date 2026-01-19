# -*- coding: utf-8 -*-
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory

# 初始化 memory（你可以换成 RedisMemory 等）
memory = ConversationBufferMemory()

# prompt 模板（你可以设计更复杂的结构）
prompt_template = PromptTemplate(
    input_variables=["history", "input"],
    template="""
你是一个 AI 助手。
以下是历史对话：
{history}
用户: {input}
AI:"""
)

def build_prompt(user_input: str) -> str:
    # 获取历史对话
    history = memory.buffer
    # 构建 prompt
    prompt = prompt_template.format(history=history, input=user_input)
    # 更新对话记忆
    memory.chat_memory.add_user_message(user_input)
    memory.chat_memory.add_ai_message("<<等待流式响应填充>>")  # 占位
    return prompt

def update_last_ai_response(full_response: str):
    memory.chat_memory.messages[-1].content = full_response
