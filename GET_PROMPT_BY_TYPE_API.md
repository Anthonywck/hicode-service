# Get Prompt By Type API 接口文档

## 概述

本文档详细说明了所有与 `get_prompt_by_type` 相关的API接口，这些接口用于根据type查询prompt内容和槽位。

## 接口列表

### 1. 前端调用接口（推荐）

#### 1.1 根据type查询prompt（POST方式）
```
POST /api/prompts/get_prompt_by_type
```

**请求体：**
```json
{
    "type": "chat"
}
```

**响应：**
```json
[
  {
    "id": 1,
    "type": "chat",
    "prompt": "你是一个有用的AI助手，请帮助用户解决问题。",
    "slot": "user_input"
  },
  {
    "id": 2,
    "type": "chat",
    "prompt": "请用友好的方式回答用户问题。",
    "slot": "user_message"
  }
]
```

**前端调用示例：**
```javascript
export async function getPrompt(promptType: string) {
    const response = await fetch(`${HICODE_SERVER_URL}/api/prompts/get_prompt_by_type`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ type: promptType })
    });
    return response.json();
}
```

### 2. 基础查询接口

#### 2.1 根据type查询所有prompt
```
GET /api/prompts/type/{prompt_type}
```

**参数：**
- `prompt_type` (path): prompt类型
- `include_slots` (query, optional): 是否包含有slot的记录，默认true

**示例：**
```bash
GET /api/prompts/type/chat
GET /api/prompts/type/chat?include_slots=false
```

**响应：**
```json
[
  {
    "id": 1,
    "type": "chat",
    "prompt": "你是一个有用的AI助手，请帮助用户解决问题。",
    "slot": "user_input"
  },
  {
    "id": 2,
    "type": "chat",
    "prompt": "请用友好的方式回答用户问题。",
    "slot": "user_message"
  }
]
```

### 3. 单个prompt查询接口

#### 3.1 根据type和slot获取单个prompt
```
GET /api/prompts/type/{prompt_type}/single
```

**参数：**
- `prompt_type` (path): prompt类型
- `slot` (query, optional): slot名称

**示例：**
```bash
GET /api/prompts/type/chat/single
GET /api/prompts/type/chat/single?slot=user_input
```

**响应：**
```json
{
  "id": 1,
  "type": "chat",
  "prompt": "你是一个有用的AI助手，请帮助用户解决问题。",
  "slot": "user_input"
}
```

### 4. 格式化查询接口

#### 4.1 根据type查询格式化数据
```
GET /api/prompts/type/{prompt_type}/content
```

**参数：**
- `prompt_type` (path): prompt类型
- `format_type` (query, optional): 返回格式，支持 "list", "dict", "simple"，默认"list"

**格式说明：**
- `list`: 返回列表格式（默认）
- `dict`: 返回以slot为key的字典格式
- `simple`: 只返回prompt内容列表

**示例：**

**List格式：**
```bash
GET /api/prompts/type/chat/content?format_type=list
```
```json
{
  "type": "chat",
  "count": 2,
  "prompts": [
    {
      "id": 1,
      "type": "chat",
      "prompt": "你是一个有用的AI助手，请帮助用户解决问题。",
      "slot": "user_input"
    },
    {
      "id": 2,
      "type": "chat",
      "prompt": "请用友好的方式回答用户问题。",
      "slot": "user_message"
    }
  ]
}
```

**Dict格式：**
```bash
GET /api/prompts/type/chat/content?format_type=dict
```
```json
{
  "type": "chat",
  "count": 2,
  "data": {
    "user_input": {
      "id": 1,
      "type": "chat",
      "prompt": "你是一个有用的AI助手，请帮助用户解决问题。",
      "slot": "user_input"
    },
    "user_message": {
      "id": 2,
      "type": "chat",
      "prompt": "请用友好的方式回答用户问题。",
      "slot": "user_message"
    }
  }
}
```

**Simple格式：**
```bash
GET /api/prompts/type/chat/content?format_type=simple
```
```json
{
  "type": "chat",
  "count": 2,
  "prompts": [
    "你是一个有用的AI助手，请帮助用户解决问题。",
    "请用友好的方式回答用户问题。"
  ]
}
```

### 5. 搜索接口

#### 5.1 根据type和关键词搜索prompt
```
GET /api/prompts/type/{prompt_type}/search
```

**参数：**
- `prompt_type` (path): prompt类型
- `keyword` (query, optional): 搜索关键词

**示例：**
```bash
GET /api/prompts/type/chat/search?keyword=AI助手
```

**响应：**
```json
[
  {
    "id": 1,
    "type": "chat",
    "prompt": "你是一个有用的AI助手，请帮助用户解决问题。",
    "slot": "user_input"
  }
]
```

#### 5.2 根据多个type搜索prompt
```
POST /api/prompts/search
```

**请求体：**
```json
{
  "types": ["chat", "translation"],
  "keyword": "助手"
}
```

**响应：**
```json
[
  {
    "id": 1,
    "type": "chat",
    "prompt": "你是一个有用的AI助手，请帮助用户解决问题。",
    "slot": "user_input"
  },
  {
    "id": 2,
    "type": "translation",
    "prompt": "请将以下文本翻译成英文：{text}",
    "slot": "text"
  }
]
```

### 6. 统计接口

#### 6.1 获取prompt统计信息
```
GET /api/prompts/statistics
```

**响应：**
```json
{
  "total_prompts": 5,
  "types_count": 2,
  "type_distribution": {
    "chat": 3,
    "translation": 2
  }
}
```

## 错误处理

所有接口都包含完善的错误处理：

### 404 错误
当找不到指定type的prompt时：
```json
{
  "detail": "No prompts found for type: chat"
}
```

### 400 错误
当参数格式不正确时：
```json
{
  "detail": "Invalid parameter format"
}
```

### 503 错误
当数据库不可用时：
```json
{
  "detail": "Database not available"
}
```

## 使用示例

### 1. 前端调用（推荐）
```javascript
// 获取chat类型的所有prompt
const prompts = await getPrompt("chat");
console.log(prompts);
```

### 2. 获取chat类型的所有prompt
```bash
curl -X POST "http://localhost:8000/api/prompts/get_prompt_by_type" \
  -H "Content-Type: application/json" \
  -d '{"type": "chat"}'
```

### 3. 获取特定slot的prompt
```bash
curl -X GET "http://localhost:8000/api/prompts/type/chat/single?slot=user_input"
```

### 4. 获取格式化的prompt内容
```bash
curl -X GET "http://localhost:8000/api/prompts/type/chat/content?format_type=dict"
```

### 5. 搜索包含关键词的prompt
```bash
curl -X GET "http://localhost:8000/api/prompts/type/chat/search?keyword=友好"
```

### 6. 多类型搜索
```bash
curl -X POST "http://localhost:8000/api/prompts/search" \
  -H "Content-Type: application/json" \
  -d '{"types": ["chat", "translation"], "keyword": "助手"}'
```

## 最佳实践

1. **前端调用**：
   - 推荐使用 `POST /api/prompts/get_prompt_by_type` 接口
   - 这是专门为前端设计的接口，匹配你的调用方式

2. **使用合适的格式**：
   - 需要完整信息时使用 `list` 格式
   - 需要以slot为key的字典时使用 `dict` 格式
   - 只需要prompt内容时使用 `simple` 格式

3. **错误处理**：
   - 始终检查响应状态码
   - 处理404错误（找不到数据）
   - 处理400错误（参数错误）
   - 处理503错误（数据库不可用）

4. **性能优化**：
   - 使用 `include_slots=false` 过滤不需要的记录
   - 使用关键词搜索减少数据传输
   - 合理使用分页参数

5. **缓存策略**：
   - 对于不经常变化的数据，考虑在客户端缓存
   - 使用ETag或Last-Modified头进行条件请求 