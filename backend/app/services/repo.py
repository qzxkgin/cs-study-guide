from __future__ import annotations

from sqlmodel import Session, select

from app.models import AbilityTag, Course, CoursePrereq, CourseTag
from app.services.recommender import CourseInfo


def load_course_infos(session: Session) -> list[CourseInfo]:
    courses = session.exec(select(Course)).all()
    tag_names = {tag.id: tag.name for tag in session.exec(select(AbilityTag)).all()}

    tags_by_course: dict[int, list[str]] = {}
    for link in session.exec(select(CourseTag)).all():
        tags_by_course.setdefault(link.course_id, []).append(tag_names[link.tag_id])

    prereqs_by_course: dict[int, list[int]] = {}
    for link in session.exec(select(CoursePrereq)).all():
        prereqs_by_course.setdefault(link.course_id, []).append(link.prereq_id)

    return [
        CourseInfo(
            id=course.id,
            code=course.code,
            name=course.name,
            credits=course.credits,
            term=course.term,
            category=course.category,
            difficulty=course.difficulty,
            tags=tuple(tags_by_course.get(course.id, [])),
            prereqs=tuple(prereqs_by_course.get(course.id, [])),
        )
        for course in courses
    ]


def load_course_details(session: Session) -> list[dict]:
    infos = {info.id: info for info in load_course_infos(session)}
    details = []
    for info in sorted(infos.values(), key=lambda c: (c.term, c.code)):
        details.append(
            {
                "id": info.id,
                "code": info.code,
                "name": info.name,
                "credits": info.credits,
                "term": info.term,
                "category": info.category,
                "difficulty": info.difficulty,
                "tags": list(info.tags),
                "prereqs": list(info.prereqs),
            }
        )
    return details
