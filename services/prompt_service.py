# services/prompt_service.py
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from models.prompt import Prompt
from typing import List, Optional, Dict, Any

class PromptService:
    @staticmethod
    def get_all_prompts(db: Session, skip: int = 0, limit: int = 100) -> List[Prompt]:
        """获取所有prompt记录"""
        return db.query(Prompt).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_prompt_by_id(db: Session, prompt_id: int) -> Optional[Prompt]:
        """根据ID获取prompt"""
        return db.query(Prompt).filter(Prompt.id == prompt_id).first()
    
    @staticmethod
    def get_prompts_by_type(db: Session, prompt_type: str, include_slots: bool = True) -> List[Prompt]:
        """根据type查询prompt内容和槽位"""
        query = db.query(Prompt).filter(Prompt.type == prompt_type)
        if not include_slots:
            query = query.filter(Prompt.slot.isnot(None))
        return query.all()
    
    @staticmethod
    def get_prompt_by_type(db: Session, prompt_type: str, slot: str = None) -> Optional[Prompt]:
        """根据type和可选的slot获取单个prompt"""
        query = db.query(Prompt).filter(Prompt.type == prompt_type)
        if slot:
            query = query.filter(Prompt.slot == slot)
        return query.first()
    
    @staticmethod
    def get_prompt_content_by_type(db: Session, prompt_type: str, format_type: str = "list") -> Dict[str, Any]:
        """根据type查询prompt内容和槽位，返回格式化的数据"""
        prompts = db.query(Prompt).filter(Prompt.type == prompt_type).all()
        
        if format_type == "list":
            return [
                {
                    "id": prompt.id,
                    "type": prompt.type,
                    "prompt": prompt.prompt,
                    "slot": prompt.slot
                }
                for prompt in prompts
            ]
        elif format_type == "dict":
            # 返回以slot为key的字典格式
            result = {}
            for prompt in prompts:
                key = prompt.slot or f"default_{prompt.id}"
                result[key] = {
                    "id": prompt.id,
                    "type": prompt.type,
                    "prompt": prompt.prompt,
                    "slot": prompt.slot
                }
            return result
        elif format_type == "simple":
            # 只返回prompt内容
            return [prompt.prompt for prompt in prompts]
        else:
            return [
                {
                    "id": prompt.id,
                    "type": prompt.type,
                    "prompt": prompt.prompt,
                    "slot": prompt.slot
                }
                for prompt in prompts
            ]
    
    @staticmethod
    def search_prompts_by_type(db: Session, prompt_type: str, keyword: str = None) -> List[Prompt]:
        """根据type和关键词搜索prompt"""
        query = db.query(Prompt).filter(Prompt.type == prompt_type)
        if keyword:
            query = query.filter(
                or_(
                    Prompt.prompt.contains(keyword),
                    Prompt.slot.contains(keyword)
                )
            )
        return query.all()
    
    @staticmethod
    def get_prompts_by_types(db: Session, prompt_types: List[str]) -> List[Prompt]:
        """根据多个type查询prompt"""
        return db.query(Prompt).filter(Prompt.type.in_(prompt_types)).all()
    
    @staticmethod
    def create_prompt(db: Session, prompt_type: str, prompt_content: str, slot: str = None) -> Prompt:
        """创建新的prompt记录"""
        prompt = Prompt(type=prompt_type, prompt=prompt_content, slot=slot)
        db.add(prompt)
        db.commit()
        db.refresh(prompt)
        return prompt
    
    @staticmethod
    def update_prompt(db: Session, prompt_id: int, **kwargs) -> Optional[Prompt]:
        """更新prompt记录"""
        prompt = db.query(Prompt).filter(Prompt.id == prompt_id).first()
        if prompt:
            for key, value in kwargs.items():
                if hasattr(prompt, key):
                    setattr(prompt, key, value)
            db.commit()
            db.refresh(prompt)
        return prompt
    
    @staticmethod
    def delete_prompt(db: Session, prompt_id: int) -> bool:
        """删除prompt记录"""
        prompt = db.query(Prompt).filter(Prompt.id == prompt_id).first()
        if prompt:
            db.delete(prompt)
            db.commit()
            return True
        return False
    
    @staticmethod
    def get_all_types(db: Session) -> List[str]:
        """获取所有不同的type类型"""
        types = db.query(Prompt.type).distinct().all()
        return [t[0] for t in types]
    
    @staticmethod
    def get_prompt_statistics(db: Session) -> Dict[str, Any]:
        """获取prompt统计信息"""
        total_count = db.query(Prompt).count()
        type_count = db.query(Prompt.type, db.func.count(Prompt.id)).group_by(Prompt.type).all()
        
        return {
            "total_prompts": total_count,
            "types_count": len(type_count),
            "type_distribution": {t[0]: t[1] for t in type_count}
        } 