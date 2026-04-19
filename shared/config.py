"""
全局路径与参数配置
所有模块通过此文件读取路径，禁止在各自模块内硬编码路径。

维护人：成员 A（项目管理）
最后更新：2026-04-19
"""

import os
from pathlib import Path

# ─────────────────────────────────────────────
# 项目根目录（自动定位，无需手动修改）
# ─────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ─────────────────────────────────────────────
# 数据存储路径
# ─────────────────────────────────────────────
DATA_DIR = PROJECT_ROOT / "data"
PDF_DIR = DATA_DIR / "pdfs"           # PDF 文件缓存目录
DB_PATH = DATA_DIR / "metadata.db"   # SQLite 元数据数据库路径
VECTOR_STORE_DIR = DATA_DIR / "chroma_db"  # ChromaDB 向量库存储目录

# ─────────────────────────────────────────────
# 配置文件路径
# ─────────────────────────────────────────────
CONFIG_DIR = PROJECT_ROOT / "config"
KOTAEMON_CONFIG = CONFIG_DIR / "kotaemon.yaml"

# ─────────────────────────────────────────────
# 运行时自动创建必要目录
# ─────────────────────────────────────────────
for _dir in [DATA_DIR, PDF_DIR, VECTOR_STORE_DIR, CONFIG_DIR]:
    _dir.mkdir(parents=True, exist_ok=True)

# ─────────────────────────────────────────────
# 检索与分块参数默认值（可被 kotaemon.yaml 覆盖）
# ─────────────────────────────────────────────
CHUNK_SIZE = 512          # token 数，约 1500 英文字符 / 1024 中文字符
CHUNK_OVERLAP = 51        # 10% 重叠，避免语义断裂
DEFAULT_TOP_K = 5         # RAG 检索默认返回数量
MAX_DOWNLOAD_CONCURRENCY = 3   # 异步下载最大并发数
DOWNLOAD_RETRY_TIMES = 3       # 下载失败最大重试次数
DOWNLOAD_RATE_LIMIT = 1.0      # 请求间隔（秒）

# ─────────────────────────────────────────────
# LLM 配置（从环境变量读取，切勿写死 Key）
# ─────────────────────────────────────────────
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
DEFAULT_LLM_MODEL = os.getenv("DEFAULT_LLM_MODEL", "deepseek-chat")  # 默认使用 DeepSeek 降成本
