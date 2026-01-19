# app/prompt_api.py
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel

router = APIRouter(prefix="/api/prompts", tags=["prompts"])

# Pydantic模型用于请求和响应
class PromptCreate(BaseModel):
    type: str
    prompt: str
    slot: str = None

class PromptUpdate(BaseModel):
    type: str = None
    prompt: str = None
    slot: str = None

class PromptResponse(BaseModel):
    id: int
    type: str
    prompt: str
    slot: str = None
    
    class Config:
        from_attributes = True

class PromptSearchRequest(BaseModel):
    types: List[str]
    keyword: str = None

# 新增：匹配前端调用的请求模型
class GetPromptByTypeRequest(BaseModel):
    prompt_type: str

# 尝试导入数据库相关模块
try:
    from models.database import get_db
    from models.prompt import Prompt
    from services.prompt_service import PromptService
    DB_AVAILABLE = True
except Exception as e:
    print(f"⚠️ 数据库模块导入失败: {e}")
    DB_AVAILABLE = False
    
    # 创建一个模拟的get_db函数
    async def get_db():
        raise HTTPException(status_code=503, detail="Database not available")

@router.get("/", response_model=List[PromptResponse])
async def get_all_prompts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取所有prompt记录"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompts = PromptService.get_all_prompts(db, skip=skip, limit=limit)
    return prompts

@router.get("/types")
async def get_all_types(db: Session = Depends(get_db)):
    """获取所有不同的type类型"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    types = PromptService.get_all_types(db)
    return {"types": types}

@router.get("/statistics")
async def get_prompt_statistics(db: Session = Depends(get_db)):
    """获取prompt统计信息"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    stats = PromptService.get_prompt_statistics(db)
    return stats

# 新增：匹配前端调用的POST接口（放在动态路由之前，确保正确匹配）
@router.post("/get_prompt_by_type", response_model=List[PromptResponse])
async def get_prompt_by_type_post(request: GetPromptByTypeRequest, db: Session = Depends(get_db)):
    """根据type查询prompt内容和槽位（POST方式，匹配前端调用）"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompts = PromptService.get_prompts_by_type(db, request.prompt_type, include_slots=True)
    if not prompts:
        raise HTTPException(status_code=404, detail=f"No prompts found for type: {request.prompt_type}")
    return prompts

@router.get("/{prompt_id}", response_model=PromptResponse)
async def get_prompt_by_id(prompt_id: int, db: Session = Depends(get_db)):
    """根据ID获取prompt"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompt = PromptService.get_prompt_by_id(db, prompt_id)
    if prompt is None:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return prompt

@router.get("/type/{prompt_type}", response_model=List[PromptResponse])
async def get_prompts_by_type(
    prompt_type: str, 
    include_slots: bool = Query(True, description="是否包含有slot的记录"),
    db: Session = Depends(get_db)
):
    """根据type查询prompt内容和槽位"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompts = PromptService.get_prompts_by_type(db, prompt_type, include_slots)
    if not prompts:
        raise HTTPException(status_code=404, detail=f"No prompts found for type: {prompt_type}")
    return prompts

@router.get("/type/{prompt_type}/single", response_model=PromptResponse)
async def get_prompt_by_type(
    prompt_type: str, 
    slot: str = Query(None, description="可选的slot参数"),
    db: Session = Depends(get_db)
):
    """根据type和可选的slot获取单个prompt"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompt = PromptService.get_prompt_by_type(db, prompt_type, slot)
    if prompt is None:
        raise HTTPException(status_code=404, detail=f"No prompt found for type: {prompt_type}")
    return prompt

@router.get("/type/{prompt_type}/content")
async def get_prompt_content_by_type(
    prompt_type: str, 
    format_type: str = Query("list", description="返回格式: list, dict, simple"),
    db: Session = Depends(get_db)
):
    """根据type查询prompt内容和槽位，返回格式化的数据"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompts = PromptService.get_prompt_content_by_type(db, prompt_type, format_type)
    if not prompts:
        raise HTTPException(status_code=404, detail=f"No prompts found for type: {prompt_type}")
    
    if format_type == "dict":
        return {
            "type": prompt_type,
            "count": len(prompts),
            "data": prompts
        }
    else:
        return {
            "type": prompt_type,
            "count": len(prompts),
            "prompts": prompts
        }

@router.get("/type/{prompt_type}/search", response_model=List[PromptResponse])
async def search_prompts_by_type(
    prompt_type: str,
    keyword: str = Query(None, description="搜索关键词"),
    db: Session = Depends(get_db)
):
    """根据type和关键词搜索prompt"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompts = PromptService.search_prompts_by_type(db, prompt_type, keyword)
    if not prompts:
        raise HTTPException(status_code=404, detail=f"No prompts found for type: {prompt_type}")
    return prompts

@router.post("/search", response_model=List[PromptResponse])
async def search_prompts_by_types(
    search_request: PromptSearchRequest,
    db: Session = Depends(get_db)
):
    """根据多个type搜索prompt"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompts = PromptService.get_prompts_by_types(db, search_request.types)
    if not prompts:
        raise HTTPException(status_code=404, detail="No prompts found for the specified types")
    return prompts

@router.post("/", response_model=PromptResponse)
async def create_prompt(prompt: PromptCreate, db: Session = Depends(get_db)):
    """创建新的prompt记录"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    return PromptService.create_prompt(
        db=db,
        prompt_type=prompt.type,
        prompt_content=prompt.prompt,
        slot=prompt.slot
    )

@router.put("/{prompt_id}", response_model=PromptResponse)
async def update_prompt(prompt_id: int, prompt_update: PromptUpdate, db: Session = Depends(get_db)):
    """更新prompt记录"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    prompt = PromptService.update_prompt(db, prompt_id, **prompt_update.dict(exclude_unset=True))
    if prompt is None:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return prompt

@router.delete("/{prompt_id}")
async def delete_prompt(prompt_id: int, db: Session = Depends(get_db)):
    """删除prompt记录"""
    if not DB_AVAILABLE:
        raise HTTPException(status_code=503, detail="Database not available")
    success = PromptService.delete_prompt(db, prompt_id)
    if not success:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return {"message": "Prompt deleted successfully"} 