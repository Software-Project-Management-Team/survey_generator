"""
全局统一数据结构定义
依据 Sprint 2 接口规范，所有成员必须使用此处定义的结构，禁止自行定义同名类型。

维护人：成员 A（项目管理）
最后更新：2026-04-19
"""

from __future__ import annotations
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


# ─────────────────────────────────────────────
# Chunk 结构：成员 D 产出 → 成员 B 消费
# ─────────────────────────────────────────────
class ChunkMetadata(BaseModel):
    """论文文本块的元数据"""
    paper_title: str = Field(..., description="论文标题")
    authors: str = Field(..., description="作者列表，逗号分隔")
    year: int = Field(..., description="发表年份")
    arxiv_id: str = Field(..., description="arXiv 论文 ID，如 2301.00001")
    section: str = Field(default="", description="所属章节标题，如 'Introduction'")


class Chunk(BaseModel):
    """统一文本块结构（成员 D 产出，成员 B 消费）"""
    text: str = Field(..., description="原始文本块内容")
    embedding: List[float] = Field(default_factory=list, description="向量，all-MiniLM-L6-v2 384 维")
    metadata: ChunkMetadata = Field(..., description="文本块元数据")


# ─────────────────────────────────────────────
# State 结构：LangGraph 全局状态（成员 A 定义，各成员引用）
# ─────────────────────────────────────────────
class PaperMeta(BaseModel):
    """单篇论文的元数据"""
    arxiv_id: str
    title: str
    authors: str
    year: int
    pdf_url: str = ""
    local_path: str = ""
    summary: str = ""


class State(BaseModel):
    """LangGraph 全局工作流状态"""
    user_query: str = Field(default="", description="用户原始输入主题")
    pdf_paths: List[str] = Field(default_factory=list, description="已下载 PDF 的本地路径列表")
    retrieved_papers: List[PaperMeta] = Field(default_factory=list, description="论文元数据列表")
    current_chapter: str = Field(default="", description="当前正在生成的章节标题")
    outline: Dict[str, Any] = Field(default_factory=dict, description="已确认的大纲（JSON 格式）")
    final_content: Dict[str, str] = Field(default_factory=dict, description="章节名 → 生成文本")
    current_step: str = Field(default="start", description="当前工作流步骤，用于条件边判断")
    error_message: Optional[str] = Field(default=None, description="错误信息（如有）")
