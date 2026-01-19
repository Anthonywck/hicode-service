# app/ai_chain.py

from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from zhipuai import ZhipuAI
from llm.ZhipuLLM import ZhipuLLM
from config.config import ZHIPUAI_API_KEY, ZHIPUAI_MODEL_NAME

zhipu_llm = ZhipuLLM(api_key=ZHIPUAI_API_KEY)

memory = ConversationBufferMemory()
conversation = ConversationChain(llm=zhipu_llm, memory=memory)

# 通过LangChain的ConversationChain来处理对话
# 这里的memory会自动管理对话历史
def run_chain(user_input: str) -> str:
    return conversation.predict(input=user_input)

# 使用ZhipuAI的流式生成器
# 这个生成器可以在需要时逐步返回结果
def stream_zhipu_response(prompt: str, include_reasoning: bool = False):
    """
    流式返回智谱AI的响应
    
    Args:
        prompt: 用户输入的提示词
        include_reasoning: 是否包含思考过程（reasoning_content），默认 False 只返回最终答案
    """
    client = ZhipuAI(api_key=ZHIPUAI_API_KEY)
    response = client.chat.completions.create(
        model=ZHIPUAI_MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        stream=True,
        thinking={
            # "type": "enabled",    # 启用深度思考模式
            "type": "disabled"    # 禁用深度思考模式
        },
        max_tokens=65536,          # 最大输出 tokens
        temperature=1.0           # 控制输出的随机性，0.0 表示确定性输出(适合严谨的知识问答），1.0 表示随机性输出（适合创意性内容输出），越小越确定，越大越随机
    )
    for chunk in response:
        if delta := chunk.choices[0].delta:
            # 深度思考模式下，可能先返回 reasoning_content（思考过程），然后返回 content（最终答案）
            # 优先返回 content（最终答案）
            if delta.content is not None:
                yield delta.content
            # 如果需要返回思考过程
            elif include_reasoning and hasattr(delta, 'reasoning_content') and delta.reasoning_content is not None:
                yield delta.reasoning_content