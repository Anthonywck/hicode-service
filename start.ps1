# 启动脚本 - 使用虚拟环境的 Python 运行 uvicorn
# 这样可以确保子进程也使用虚拟环境

Write-Host "启动 FastAPI 服务..." -ForegroundColor Green

# 检查虚拟环境是否存在
if (-not (Test-Path "venv\Scripts\python.exe")) {
    Write-Host "错误：虚拟环境不存在！请先运行 .\setup.ps1" -ForegroundColor Red
    exit 1
}

# 获取虚拟环境的 Python 路径
$venvPython = Resolve-Path "venv\Scripts\python.exe"

# 设置环境变量，确保子进程使用正确的 Python
$env:PYTHONPATH = $PWD
$env:PYTHON_EXECUTABLE = $venvPython

# 使用虚拟环境的 Python 运行 uvicorn
& $venvPython -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

