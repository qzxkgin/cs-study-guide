from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CourseInfo:
    id: int
    code: str
    name: str
    credits: float
    term: int
    category: str
    difficulty: int
    tags: tuple[str, ...] = ()
    prereqs: tuple[int, ...] = ()


@dataclass(frozen=True)
class Recommendation:
    course: CourseInfo
    score: float
    reason: str


TARGET_TAGS: dict[str, tuple[str, ...]] = {
    "保研": ("算法", "机器学习", "科研", "学科基础"),
    "AI": ("机器学习", "人工智能", "数学", "算法"),
    "就业": ("工程", "后端", "数据库", "网络"),
}


def recommend(
    courses: list[CourseInfo],
    completed: set[int],
    target_term: int,
    target: str = "保研",
    max_credits: float = 20.0,
) -> tuple[list[Recommendation], list[str]]:
    warnings: list[str] = []
    done = set(completed)
    target_tags = set(TARGET_TAGS.get(target, ()))

    candidates: list[tuple[float, CourseInfo]] = []
    blocked: dict[int, list[int]] = {}

    for course in courses:
        if course.id in done:
            continue
        missing = [pid for pid in course.prereqs if pid not in done]
        if missing:
            blocked[course.id] = missing
            continue
        candidates.append((_score(course, target_tags, target_term), course))

    candidates, lab_note = _drop_orphan_labs(candidates, courses, done)
    candidates.sort(key=lambda item: (-item[0], item[1].term, item[1].credits))

    picked: list[Recommendation] = []
    total = 0.0
    for score, course in candidates:
        if total + course.credits > max_credits:
            continue
        total += course.credits
        picked.append(
            Recommendation(
                course=course,
                score=round(score, 2),
                reason=_reason(course, target, target_tags, target_term),
            )
        )

    if not picked:
        warnings.append("当前条件下没有可推荐的课程：可能主干课已修完，或先修条件未满足。")
    elif total < max_credits * 0.4:
        warnings.append(
            f"推荐学分合计 {total:g}，低于上限 {max_credits:g} 的 40%，可考虑加修选修或提前修课。"
        )
    if blocked:
        warnings.append(f"另有 {len(blocked)} 门课因先修未满足被排除。")
    if lab_note:
        warnings.append(f"{lab_note} 门实验课需随理论课一起修读，本次未单独推荐。")

    return picked, warnings


def _drop_orphan_labs(
    candidates: list[tuple[float, CourseInfo]],
    courses: list[CourseInfo],
    done: set[int],
) -> tuple[list[tuple[float, CourseInfo]], int]:
    """实验课只有在其同名理论课同时可修时才有意义，否则合并到理论课一起考虑。"""
    candidate_ids = {course.id for _, course in candidates}
    by_name = {course.name: course for course in courses}
    kept: list[tuple[float, CourseInfo]] = []
    dropped = 0
    for score, course in candidates:
        if course.name.endswith("实验"):
            base = by_name.get(course.name[:-2])
            if base is not None and base.id not in done and base.id not in candidate_ids:
                dropped += 1
                continue
        kept.append((score, course))
    return kept, dropped


def _score(course: CourseInfo, target_tags: set[str], target_term: int) -> float:
    score = 1.0
    if course.term == target_term:
        score += 3.0
    elif course.term < target_term:
        score += 2.0
    score += 1.5 * len(set(course.tags) & target_tags)
    if course.category == "专业核心":
        score += 1.0
    score -= 0.4 * (course.difficulty - 2)
    return score


def _reason(
    course: CourseInfo,
    target: str,
    target_tags: set[str],
    target_term: int,
) -> str:
    parts: list[str] = []
    if course.term == target_term:
        parts.append("培养方案安排在本学期")
    elif course.term < target_term:
        parts.append("培养方案更早安排，属于需要补修的课")
    else:
        parts.append("培养方案安排更晚，先修已满足可提前修读")
    matched = sorted(set(course.tags) & target_tags)
    if matched:
        parts.append(f"匹配{target}方向：" + "、".join(matched))
    if course.category == "专业核心":
        parts.append("专业核心课，绩点权重高")
    return "；".join(parts)
