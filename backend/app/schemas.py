from __future__ import annotations

from pydantic import BaseModel, Field


class CourseOut(BaseModel):
    id: int
    code: str
    name: str
    credits: float
    term: int
    category: str
    difficulty: int
    tags: list[str] = []
    prereqs: list[int] = []


class ProfileIn(BaseModel):
    grade: str = ""
    major: str = "计算机科学与技术"
    target: str = "保研"
    weekly_hours: int = 12
    max_credits: float = 20.0
    completed: list[int] = []


class PlanRequest(BaseModel):
    profile: ProfileIn
    target_term: int = Field(ge=1, le=8)


class PlanItem(BaseModel):
    course: CourseOut
    score: float
    reason: str


class PlanResponse(BaseModel):
    items: list[PlanItem]
    total_credits: float
    warnings: list[str] = []


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]
