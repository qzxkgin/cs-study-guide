from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.db import get_session
from app.schemas import CourseOut
from app.services.repo import load_course_details

router = APIRouter(tags=["courses"])


@router.get("/courses", response_model=list[CourseOut])
def list_courses(session: Session = Depends(get_session)) -> list[CourseOut]:
    return [CourseOut(**row) for row in load_course_details(session)]
