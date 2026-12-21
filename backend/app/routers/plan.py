from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.db import get_session
from app.schemas import CourseOut, PlanItem, PlanRequest, PlanResponse
from app.services.recommender import CourseInfo, recommend
from app.services.repo import load_course_infos

router = APIRouter(tags=["plan"])


def _to_out(info: CourseInfo) -> CourseOut:
    return CourseOut(
        id=info.id,
        code=info.code,
        name=info.name,
        credits=info.credits,
        term=info.term,
        category=info.category,
        difficulty=info.difficulty,
        tags=list(info.tags),
        prereqs=list(info.prereqs),
    )


@router.post("/plan", response_model=PlanResponse)
def build_plan(
    payload: PlanRequest, session: Session = Depends(get_session)
) -> PlanResponse:
    profile = payload.profile
    picked, warnings = recommend(
        load_course_infos(session),
        set(profile.completed),
        payload.target_term,
        target=profile.target,
        max_credits=profile.max_credits,
    )
    items = [
        PlanItem(course=_to_out(rec.course), score=rec.score, reason=rec.reason)
        for rec in picked
    ]
    return PlanResponse(
        items=items,
        total_credits=round(sum(rec.course.credits for rec in picked), 1),
        warnings=warnings,
    )
