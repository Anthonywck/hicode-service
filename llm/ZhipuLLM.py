# app/ZhipuLLM.py

from langchain.llms.base import LLM
from typing import Optional, List, Any
# 旧代码注释
# from zhipuai import ZhipuAI
from langchain.schema import Generation

# 新代码：使用 zai SDK
from zai import ZhipuAiClient

class ZhipuLLM(LLM):
    model: str = "glm-4.6"
    api_key: str = ""

    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        # 旧代码注释
        # client = ZhipuAI(api_key=self.api_key)
        # response = client.chat.completions.create(
        #     model=self.model,
        #     messages=[{"role": "user", "content": prompt}],
        #     stream=False
        # )
        # print(response)
        # return response.choices[0].message.content
        
        # 新代码：使用 ZhipuAiClient
        client = ZhipuAiClient(api_key=self.api_key)
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            thinking={
                "type": "enabled"
            }
        )
        print(response.choices[0].message)
        return response.choices[0].message.content

    @property
    def _llm_type(self) -> str:
        return "zhipu-custom"
