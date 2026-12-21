from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.db import get_session
from app.services.repo import load_course_details

router = APIRouter(tags=["graph"])


@router.get("/graph")
def course_graph(session: Session = Depends(get_session)) -> dict:
    details = load_course_details(session)
    nodes = [
        {
            "id": row["id"],
            "name": row["name"],
            "code": row["code"],
            "term": row["term"],
            "category": row["category"],
            "credits": row["credits"],
        }
        for row in details
    ]
    edges = [
        {"source": prereq_id, "target": row["id"]}
        for row in details
        for prereq_id in row["prereqs"]
    ]
    return {"nodes": nodes, "edges": edges}
