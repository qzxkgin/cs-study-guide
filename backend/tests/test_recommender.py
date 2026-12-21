from app.services.recommender import CourseInfo, recommend


def course(
    cid: int,
    term: int = 1,
    prereqs: tuple[int, ...] = (),
    tags: tuple[str, ...] = (),
    category: str = "专业核心",
    credits: float = 3.0,
    difficulty: int = 2,
) -> CourseInfo:
    return CourseInfo(
        id=cid,
        code=f"CS{cid:03d}",
        name=f"课程{cid}",
        credits=credits,
        term=term,
        category=category,
        difficulty=difficulty,
        tags=tags,
        prereqs=prereqs,
    )


def test_completed_courses_are_skipped() -> None:
    courses = [course(1), course(2)]
    picked, _ = recommend(courses, {1}, target_term=1, max_credits=30)
    assert [item.course.id for item in picked] == [2]


def test_prerequisite_required() -> None:
    courses = [course(1, term=1), course(2, term=2, prereqs=(1,))]
    picked, warnings = recommend(courses, set(), target_term=2, max_credits=30)
    assert [item.course.id for item in picked] == [1]
    assert any("先修" in warning for warning in warnings)


def test_credit_cap_respected() -> None:
    courses = [course(cid, credits=5.0) for cid in range(1, 6)]
    picked, _ = recommend(courses, set(), target_term=1, max_credits=10)
    assert sum(item.course.credits for item in picked) <= 10


def test_target_term_is_preferred() -> None:
    courses = [course(1, term=1), course(2, term=2)]
    picked, _ = recommend(courses, set(), target_term=2, max_credits=30)
    assert picked[0].course.id == 2


def test_target_tags_give_higher_score() -> None:
    courses = [
        course(1, tags=("机器学习",), category="专业选修"),
        course(2, tags=(), category="专业选修"),
    ]
    picked, _ = recommend(courses, set(), target_term=1, target="保研", max_credits=30)
    assert picked[0].course.id == 1


def test_orphan_lab_is_dropped() -> None:
    base = CourseInfo(
        id=1, code="CS001", name="数据结构", credits=3.0, term=3,
        category="学科基础", difficulty=3, tags=(), prereqs=(9,),
    )
    lab = CourseInfo(
        id=2, code="CS002", name="数据结构实验", credits=0.5, term=3,
        category="学科基础", difficulty=2, tags=(), prereqs=(),
    )
    picked, warnings = recommend([base, lab], set(), target_term=3, max_credits=30)
    assert [item.course.id for item in picked] == []
    assert any("实验课" in warning for warning in warnings)


def test_lab_kept_when_base_available() -> None:
    base = CourseInfo(
        id=1, code="CS001", name="数据结构", credits=3.0, term=3,
        category="学科基础", difficulty=3, tags=(), prereqs=(),
    )
    lab = CourseInfo(
        id=2, code="CS002", name="数据结构实验", credits=0.5, term=3,
        category="学科基础", difficulty=2, tags=(), prereqs=(),
    )
    picked, _ = recommend([base, lab], set(), target_term=3, max_credits=30)
    assert {item.course.id for item in picked} == {1, 2}
