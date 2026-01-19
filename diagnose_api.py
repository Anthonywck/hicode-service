# diagnose_api.py - API诊断脚本
import uvicorn
from fastapi import FastAPI
from fastapi.testclient import TestClient

def test_api_routes():
    """测试API路由是否正确注册"""
    try:
        # 尝试导入主应用
        from app.main import app
        print("✅ 主应用导入成功")
        
        # 创建测试客户端
        client = TestClient(app)
        
        # 获取OpenAPI规范
        response = client.get("/openapi.json")
        if response.status_code == 200:
            openapi_spec = response.json()
            paths = openapi_spec.get("paths", {})
            
            print(f"✅ API规范获取成功，共有 {len(paths)} 个路径")
            
            # 检查prompt相关路径
            prompt_paths = [path for path in paths.keys() if "/api/prompts" in path]
            print(f"📋 Prompt API路径数量: {len(prompt_paths)}")
            
            for path in prompt_paths:
                print(f"  - {path}")
                
        else:
            print(f"❌ 无法获取API规范: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        
        # 尝试简化版本
        try:
            from app.main_simple import app
            print("✅ 简化版本导入成功")
            
            client = TestClient(app)
            response = client.get("/openapi.json")
            if response.status_code == 200:
                openapi_spec = response.json()
                paths = openapi_spec.get("paths", {})
                
                print(f"✅ 简化版本API规范获取成功，共有 {len(paths)} 个路径")
                
                prompt_paths = [path for path in paths.keys() if "/api/prompts" in path]
                print(f"📋 Prompt API路径数量: {len(prompt_paths)}")
                
                for path in prompt_paths:
                    print(f"  - {path}")
            else:
                print(f"❌ 简化版本也无法获取API规范: {response.status_code}")
                
        except Exception as e2:
            print(f"❌ 简化版本也失败: {e2}")

if __name__ == "__main__":
    print("🔍 开始诊断API路由...")
    test_api_routes()
    print("\n💡 建议:")
    print("1. 如果看到Prompt API路径，说明接口已正确注册")
    print("2. 如果没有看到，请使用 python run_simple.py 启动简化版本")
    print("3. 访问 http://localhost:8000/docs 查看API文档") 