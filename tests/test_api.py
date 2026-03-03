from datetime import datetime, timedelta

from app.extensions import db
from app.models import Figure, Prayer, SensitiveWord, Subject


def _post_prayer(client, subject_slug="math", content="愿线代顺利", ack=True):
    return client.post(
        "/api/prayers",
        json={
            "subject_slug": subject_slug,
            "nickname": "测试考生",
            "content": content,
            "ack_disclaimer": ack,
        },
    )


def test_get_subjects_seeded(client):
    res = client.get("/api/subjects")
    data = res.get_json()

    assert res.status_code == 200
    assert len(data["items"]) >= 6


def test_create_prayer_success(client):
    res = _post_prayer(client)
    data = res.get_json()

    assert res.status_code == 201
    assert data["item"]["subjectSlug"] == "math"
    assert data["item"]["content"] == "愿线代顺利"


def test_create_prayer_requires_disclaimer(client):
    res = _post_prayer(client, ack=False)
    assert res.status_code == 400


def test_create_prayer_sensitive_block(client, app):
    with app.app_context():
        db.session.add(SensitiveWord(word="背刺答案", level="block"))
        db.session.commit()

    res = _post_prayer(client, content="今晚去背刺答案")
    data = res.get_json()

    assert res.status_code == 422
    assert "安全策略" in data["error"]


def test_create_prayer_rate_limit(client):
    first = _post_prayer(client, content="第一条")
    second = _post_prayer(client, content="第二条")

    assert first.status_code == 201
    assert second.status_code == 429


def test_like_idempotent(client, app):
    created = _post_prayer(client, content="愿离散数学平安")
    prayer_id = created.get_json()["item"]["id"]

    first_like = client.post(f"/api/prayers/{prayer_id}/like")
    second_like = client.post(f"/api/prayers/{prayer_id}/like")

    assert first_like.status_code == 200
    assert second_like.status_code == 409


def test_hidden_prayer_not_in_wall(client, app):
    with app.app_context():
        subject = Subject.query.filter_by(slug="math").one()
        visible = Prayer(
            subject_id=subject.id,
            nickname="A",
            content="可见内容",
            status="approved",
            ip_hash="x",
            ua_hash="y",
        )
        hidden = Prayer(
            subject_id=subject.id,
            nickname="B",
            content="隐藏内容",
            status="hidden",
            ip_hash="x2",
            ua_hash="y2",
        )
        db.session.add_all([visible, hidden])
        db.session.commit()

    res = client.get("/api/prayers?sort=latest&subject=math")
    data = res.get_json()

    contents = [item["content"] for item in data["items"]]
    assert "可见内容" in contents
    assert "隐藏内容" not in contents


def test_hot_sort_pinned_bonus(client, app):
    with app.app_context():
        subject = Subject.query.filter_by(slug="math").one()
        pinned = Prayer(
            subject_id=subject.id,
            nickname="Pinned",
            content="置顶权重测试",
            status="approved",
            is_pinned=True,
            like_count=0,
            ip_hash="p1",
            ua_hash="p2",
            created_at=datetime.utcnow() - timedelta(hours=1),
        )
        popular = Prayer(
            subject_id=subject.id,
            nickname="Popular",
            content="热门权重测试",
            status="approved",
            is_pinned=False,
            like_count=6,
            ip_hash="q1",
            ua_hash="q2",
            created_at=datetime.utcnow(),
        )
        db.session.add_all([pinned, popular])
        db.session.commit()

    res = client.get("/api/prayers?sort=hot&subject=math")
    data = res.get_json()

    assert res.status_code == 200
    assert data["items"][0]["content"] == "置顶权重测试"


def test_get_figure_detail(client, app):
    with app.app_context():
        figure = Figure.query.join(Subject).filter(Subject.slug == "math").first()
        figure_id = figure.id

    res = client.get(f"/api/figures/{figure_id}")
    data = res.get_json()

    assert res.status_code == 200
    assert data["item"]["id"] == figure_id
    assert data["item"]["subjectSlug"] == "math"


def test_figure_flower_and_brain_actions(client, app):
    with app.app_context():
        figure = Figure.query.join(Subject).filter(Subject.slug == "physics").first()
        figure_id = figure.id

    flower = client.post(f"/api/figures/{figure_id}/flower")
    brain = client.post(f"/api/figures/{figure_id}/brain")

    assert flower.status_code == 200
    assert brain.status_code == 200
    assert flower.get_json()["flowerCount"] >= 1
    assert brain.get_json()["brainPurchaseCount"] >= 1
