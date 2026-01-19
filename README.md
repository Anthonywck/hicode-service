# Hi Code Service - MySQL API 接口

这是一个基于 FastAPI + SQLAlchemy 的 MySQL 数据库查询接口服务。

## 项目结构

```
hi_code_service/
├── app/
│   ├── main.py              # 主应用文件
│   └── prompt_api.py        # Prompt API接口
├── config/
│   └── config.py            # 配置文件
├── models/
│   ├── database.py          # 数据库连接配置
│   └── prompt.py            # Prompt数据模型
├── services/
│   └── prompt_service.py    # Prompt业务逻辑
├── requirements.txt          # 依赖包
├── run.py                   # 启动脚本
├── test_db_connection.py    # 数据库连接测试
└── test_prompt_api.http     # API测试文件
```

## 数据库配置

数据库连接信息在 `config/config.py` 中配置：

- Host: 192.168.3.27
- Port: 3306
- User: hicode
- Password: hicode@911225
- Database: hicode

## 环境设置

### 1. 创建虚拟环境（首次设置）

项目使用虚拟环境来管理依赖，避免每次重启后需要重新安装包。

**Windows PowerShell:**
```powershell
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
.\venv\Scripts\Activate.ps1

# 安装依赖
pip install -r requirements.txt
```

**注意：** 如果 PowerShell 执行策略限制，可能需要先运行：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 2. 配置 Cursor/VS Code 使用虚拟环境

项目已包含 `.vscode/settings.json` 配置，Cursor/VS Code 会自动使用项目虚拟环境。

如果自动激活失败，可以：
1. 按 `Ctrl+Shift+P` 打开命令面板
2. 输入 `Python: Select Interpreter`
3. 选择 `.\venv\Scripts\python.exe`

### 3. 每次使用前激活虚拟环境（如果终端未自动激活）

在 PowerShell 中运行：
```powershell
.\venv\Scripts\Activate.ps1
```

激活后，终端提示符前会显示 `(venv)`，表示虚拟环境已激活。

## 安装依赖

如果虚拟环境已激活，直接运行：

```bash
pip install -r requirements.txt
```

## 数据库连接测试

在启动服务前，建议先测试数据库连接：

```bash
python test_db_connection.py
```

## 启动服务

**方式1：使用启动脚本（推荐）**
```powershell
.\start.ps1
```

**方式2：使用 Python 脚本**
```bash
python run.py
```

**方式3：使用 uvicorn 模块（推荐，确保使用虚拟环境）**

**推荐方式（使用虚拟环境的 Python）：**
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**或者直接使用 uvicorn 命令（需要确保虚拟环境已激活）：**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

> **注意：** 如果使用 `uvicorn` 命令时子进程仍使用全局 Python，请使用 `python -m uvicorn` 方式。

## API 接口

### Prompt 表接口

#### 1. 获取所有prompt记录
```
GET /api/prompts/
```

#### 2. 获取所有不同的type类型
```
GET /api/prompts/types
```

#### 3. 根据ID获取prompt
```
GET /api/prompts/{prompt_id}
```

#### 4. 根据type查询prompt内容和槽位
```
GET /api/prompts/type/{prompt_type}
```

#### 5. 根据type查询prompt内容和槽位（格式化数据）
```
GET /api/prompts/type/{prompt_type}/content
```

#### 6. 创建新的prompt记录
```
POST /api/prompts/
Content-Type: application/json

{
    "type": "chat",
    "prompt": "你是一个有用的AI助手，请帮助用户解决问题。",
    "slot": "user_input"
}
```

#### 7. 更新prompt记录
```
PUT /api/prompts/{prompt_id}
Content-Type: application/json

{
    "type": "chat",
    "prompt": "更新后的prompt内容",
    "slot": "updated_slot"
}
```

#### 8. 删除prompt记录
```
DELETE /api/prompts/{prompt_id}
```

## 数据库表结构

Prompt表包含以下字段：
- `id`: 自增主键
- `type`: 类型字段（索引）
- `prompt`: prompt内容（Text类型）
- `slot`: 槽位信息（可选）

## 快速设置（首次使用）

运行以下 PowerShell 脚本一键设置环境：

```powershell
.\setup.ps1
```

如果遇到执行策略限制，先运行：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 故障排除

### 0. 虚拟环境和依赖问题

**问题：** 每次重启 Cursor 后，`uvicorn` 或 `fastapi` 等命令找不到

**解决方案：**
1. 确保已创建虚拟环境：`python -m venv venv`
2. 激活虚拟环境：`.\venv\Scripts\Activate.ps1`
3. 在虚拟环境中安装依赖：`pip install -r requirements.txt`
4. 检查 Cursor/VS Code 是否使用了正确的 Python 解释器（应该指向 `venv\Scripts\python.exe`）

**验证虚拟环境是否激活：**
- 终端提示符前应该显示 `(venv)`
- 运行 `python -c "import sys; print(sys.executable)"` 应该显示 `...\venv\Scripts\python.exe`

**如果终端未自动激活虚拟环境：**
- 手动运行 `.\venv\Scripts\Activate.ps1`
- **推荐：** 使用 `python -m uvicorn app.main:app --reload` 代替 `uvicorn app.main:app --reload`，这样可以确保子进程也使用虚拟环境的 Python

### 1. 数据库连接问题

如果遇到数据库连接错误，请检查：

1. **网络连接**：确保可以访问 192.168.3.27:3306
2. **数据库服务**：确保MySQL服务正在运行
3. **用户权限**：确保hicode用户有访问hicode数据库的权限
4. **密码编码**：密码中的特殊字符已自动进行URL编码

### 2. 缺少依赖包

如果遇到模块缺失错误，请安装：

```bash
pip install pymysql cryptography
```

### 3. 认证方法问题

MySQL 8.0+ 使用 `caching_sha2_password` 认证，需要安装 `cryptography` 包：

```bash
pip install cryptography
```

## 测试API

使用提供的 `test_prompt_api.http` 文件在 VS Code 中测试API接口。

## 访问API文档

启动服务后，可以访问以下地址查看API文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 注意事项

- 服务启动时会自动尝试连接数据库
- 如果数据库连接失败，服务仍会启动，但Prompt API将不可用
- 其他API（如chat接口）不受数据库连接影响 