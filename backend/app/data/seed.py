from __future__ import annotations

from sqlmodel import Session, select

from app.data.curriculum import CURRICULUM
from app.db import engine
from app.models import AbilityTag, Course, CoursePrereq, CourseTag


SEED_COURSES = CURRICULUM


def seed_if_empty() -> None:
    with Session(engine) as session:
        if session.exec(select(Course)).first():
            return
        _seed(session)


def _seed(session: Session) -> None:
    by_code = {row["code"]: row for row in SEED_COURSES}
    code_to_id: dict[str, int] = {}
    for row in SEED_COURSES:
        course = Course(
            code=row["code"],
            name=row["name"],
            credits=row["credits"],
            term=row["term"],
            category=row["category"],
            difficulty=row["difficulty"],
        )
        session.add(course)
        session.flush()
        code_to_id[row["code"]] = course.id

    tag_ids: dict[str, int] = {}
    for row in SEED_COURSES:
        for tag_name in row["tags"]:
            if tag_name not in tag_ids:
                tag = AbilityTag(name=tag_name)
                session.add(tag)
                session.flush()
                tag_ids[tag_name] = tag.id
            session.add(
                CourseTag(course_id=code_to_id[row["code"]], tag_id=tag_ids[tag_name])
            )
        for prereq_code in row["prereqs"]:
            prereq = by_code.get(prereq_code)
            if prereq is None:
                continue
            # 先修课必须安排在当前课程之前，否则会导致该课程永远无法满足先修
            if prereq["term"] >= row["term"]:
                continue
            session.add(
                CoursePrereq(
                    course_id=code_to_id[row["code"]],
                    prereq_id=code_to_id[prereq_code],
                )
            )
    session.commit()
