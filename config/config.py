# -*- coding: utf-8 -*-
"""
Configuration file for the application.
"""
import os
from urllib.parse import quote_plus


# 设置 OpenAI Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-openai-key")
ZHIPUAI_MODEL_NAME = "glm-4.6"
# ZHIPUAI_MODEL_NAME = "glm-4.5v"
ZHIPUAI_API_KEY = os.getenv("ZHIPU_API_KEY", "35a6d6076b46421196c44deeaba5d893.UMD3ETjYH8WDkTjx")

# MySQL数据库配置
MYSQL_HOST = os.getenv("MYSQL_HOST", "192.168.3.49")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3306"))
MYSQL_USER = os.getenv("MYSQL_USER", "hicode")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "hicode@911225")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "hicode")

# 对密码进行URL编码，处理特殊字符
ENCODED_PASSWORD = quote_plus(MYSQL_PASSWORD)

# 数据库连接URL
DATABASE_URL = f"mysql+pymysql://{MYSQL_USER}:{ENCODED_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"