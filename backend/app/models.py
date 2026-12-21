from __future__ import annotations

from typing import Optional

from sqlmodel import Field, SQLModel


class Course(SQLModel, table=True):
    __tablename__ = "courses"

    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(unique=True, index=True)
    name: str
    credits: float
    term: int
    category: str = "专业核心"
    difficulty: int = 2


class CoursePrereq(SQLModel, table=True):
    __tablename__ = "course_prereq"

    course_id: int = Field(foreign_key="courses.id", primary_key=True)
    prereq_id: int = Field(foreign_key="courses.id", primary_key=True)


class AbilityTag(SQLModel, table=True):
    __tablename__ = "ability_tags"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True)


class CourseTag(SQLModel, table=True):
    __tablename__ = "course_tags"

    course_id: int = Field(foreign_key="courses.id", primary_key=True)
    tag_id: int = Field(foreign_key="ability_tags.id", primary_key=True)


class UserProfile(SQLModel, table=True):
    __tablename__ = "user_profiles"

    id: Optional[int] = Field(default=None, primary_key=True)
    nickname: str = ""
    grade: str = ""
    major: str = "计算机科学与技术"
    target: str = "保研"
    weekly_hours: int = 12
    max_credits: float = 20.0
    completed: str = "[]"
