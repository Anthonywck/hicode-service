# app/main_simple.py - 简化版本，确保API接口显示

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import StreamingResponse
from ai_chain.ZhipuChain import run_chain
from ai_chain.LangchainSetup import build_prompt, update_last_ai_response
from ai_chain.ZhipuChain import stream_zhipu_response

app = FastAPI(
    title="Hi Code Service API",
    description="MySQL数据库查询接口服务",
    version="1.0.0"
)

# 直接导入prompt API，不依赖数据库连接
try:
    from .prompt_api import router as prompt_router
    app.include_router(prompt_router)
    print("✅ Prompt API路由已添加")
except Exception as e:
    print(f"⚠️ Prompt API路由添加失败: {e}")
    # 创建一个简单的测试路由
    @app.get("/api/prompts/test")
    async def test_prompt_api():
        return {"message": "Prompt API test endpoint"}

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

@app.post("/chat_stream")
async def chat_stream(query: Query):
    print(query.message)
    prompt = query.message
    async def event_generator():
        full_response = ""
        for chunk in stream_zhipu_response(prompt):
            full_response += chunk
            yield f"data: {chunk}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream") 