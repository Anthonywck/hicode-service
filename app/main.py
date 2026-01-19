# app/main.py

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import StreamingResponse
from ai_chain.ZhipuChain import run_chain
from ai_chain.LangchainSetup import build_prompt, update_last_ai_response
from ai_chain.ZhipuChain import stream_zhipu_response

app = FastAPI()

# 导入prompt API路由（总是注册，即使数据库连接失败）
try:
    from .prompt_api import router as prompt_router
    # 包含prompt API路由
    app.include_router(prompt_router)
    print("✅ Prompt API路由已注册")
except Exception as e:
    print(f"⚠️ Prompt API路由注册失败: {e}")

# 尝试初始化数据库连接和创建表
try:
    from models.database import engine
    from models import prompt
    
    # 创建数据库表
    prompt.Base.metadata.create_all(bind=engine)
    print("✅ 数据库连接成功，数据库表已创建")
except Exception as e:
    print(f"⚠️ 数据库连接失败: {e}")
    print("请检查数据库配置和网络连接")
    print("⚠️ Prompt API将返回503错误，直到数据库连接成功")

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


class Query(BaseModel):
    message: str

@app.post("/chat")
async def chat(query: Query):
    reply = run_chain(query.message)
    return {"response": reply}


class Query(BaseModel):
    message: str


@app.post("/chat_stream")
async def chat_stream(query: Query):
    print(query.message)
    # prompt = build_prompt(query.message)
    prompt = query.message
    async def event_generator():
        full_response = ""
        for chunk in stream_zhipu_response(prompt):
            # 确保 chunk 不为 None
            if chunk is not None:
                full_response += chunk
                yield f"data: {chunk}\n\n"

        # update_last_ai_response(full_response)

    return StreamingResponse(event_generator(), media_type="text/event-stream")