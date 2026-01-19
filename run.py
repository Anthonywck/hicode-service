# run.py
import uvicorn
import sys
import os

if __name__ == "__main__":
    # 确保使用当前 Python 解释器
    # 这对于 Windows 上的 reload 功能很重要
    python_executable = sys.executable
    
    # 设置环境变量，确保子进程也使用正确的 Python
    os.environ["PYTHON_EXECUTABLE"] = python_executable
    os.environ["PYTHONPATH"] = os.getcwd()
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 