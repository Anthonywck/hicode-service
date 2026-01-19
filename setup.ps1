# 项目环境设置脚本
# 用于首次设置虚拟环境并安装依赖

Write-Host "=== Hi Code Service 环境设置 ===" -ForegroundColor Green

# 检查虚拟环境是否存在
if (-not (Test-Path "venv")) {
    Write-Host "创建虚拟环境..." -ForegroundColor Yellow
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "虚拟环境创建失败！" -ForegroundColor Red
        exit 1
    }
    Write-Host "虚拟环境创建成功！" -ForegroundColor Green
} else {
    Write-Host "虚拟环境已存在，跳过创建步骤" -ForegroundColor Yellow
}

# 激活虚拟环境
Write-Host "激活虚拟环境..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# 升级 pip
Write-Host "升级 pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip

# 安装依赖
Write-Host "安装项目依赖..." -ForegroundColor Yellow
pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n=== 环境设置完成！ ===" -ForegroundColor Green
    Write-Host "现在可以运行以下命令启动服务：" -ForegroundColor Cyan
    Write-Host "  python run.py" -ForegroundColor White
    Write-Host "  或" -ForegroundColor White
    Write-Host "  uvicorn app.main:app --reload" -ForegroundColor White
} else {
    Write-Host "依赖安装失败，请检查 requirements.txt 文件" -ForegroundColor Red
    exit 1
}

