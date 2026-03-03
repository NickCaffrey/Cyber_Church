import random
from uuid import uuid4

from flask import Blueprint, current_app, jsonify, request, session
from sqlalchemy import case, func

from ..constants import ORACLE_LINES
from ..extensions import db
from ..models import Figure, Prayer, PrayerLike, SensitiveWord, Subject
from ..services.moderation import validate_prayer_content
from ..services.rate_limit import build_actor_hash, consume_rate_limit, sha256_text


bp = Blueprint("api", __name__, url_prefix="/api")


def _client_ip() -> str:
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.remote_addr or "0.0.0.0"


def _client_ua() -> str:
    return request.headers.get("User-Agent", "unknown")


def _ensure_session_id() -> str:
    session_id = session.get("session_id")
    if not session_id:
        session_id = str(uuid4())
        session["session_id"] = session_id
    return session_id


def _parse_positive_int(value, default: int, minimum: int, maximum: int) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        return default
    return max(minimum, min(maximum, parsed))


def _parse_ack_value(value) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value == 1
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "on"}
    return False


def _consume_figure_action(action: str) -> tuple[bool, int]:
    session_id = _ensure_session_id()

    if action == "flower":
        limit_count = current_app.config["FLOWER_RATE_LIMIT_COUNT"]
        window_seconds = current_app.config["FLOWER_RATE_LIMIT_WINDOW"]
        action_name = "figure_flower"
    else:
        limit_count = current_app.config["BRAIN_RATE_LIMIT_COUNT"]
        window_seconds = current_app.config["BRAIN_RATE_LIMIT_WINDOW"]
        action_name = "figure_brain"

    return consume_rate_limit(
        action=action_name,
        actor_hash=sha256_text(session_id),
        limit_count=limit_count,
        window_seconds=window_seconds,
    )


@bp.get("/subjects")
def get_subjects():
    subjects = Subject.query.order_by(Subject.id.asc()).all()
    return jsonify({"items": [item.to_dict() for item in subjects]})


@bp.get("/altars/<subject_slug>")
def get_altar(subject_slug):
    subject = Subject.query.filter_by(slug=subject_slug).one_or_none()
    if not subject:
        return jsonify({"error": "学科不存在。"}), 404

    lines = ORACLE_LINES.get(subject_slug, ["今天也请继续努力。"])
    oracle = random.choice(lines)

    figures = Figure.query.filter_by(subject_id=subject.id).order_by(Figure.id.asc()).all()

    return jsonify(
        {
            "subject": subject.to_dict(),
            "figures": [figure.to_dict() for figure in figures],
            "oracle": oracle,
            "oraclePool": lines,
        }
    )


@bp.get("/figures/<int:figure_id>")
def get_figure(figure_id):
    figure = Figure.query.filter_by(id=figure_id).one_or_none()
    if not figure:
        return jsonify({"error": "人物不存在。"}), 404

    payload = figure.to_dict()
    payload["subjectName"] = figure.subject.name_zh if figure.subject else ""
    return jsonify({"item": payload})


@bp.post("/figures/<int:figure_id>/flower")
def offer_flower(figure_id):
    figure = Figure.query.filter_by(id=figure_id).one_or_none()
    if not figure:
        return jsonify({"error": "人物不存在。"}), 404

    allowed, retry_after = _consume_figure_action(action="flower")
    if not allowed:
        return jsonify({"error": "送花太快了，请稍后再试。", "retryAfter": retry_after}), 429

    figure.flower_count += 1
    db.session.commit()

    return jsonify(
        {
            "id": figure.id,
            "flowerCount": figure.flower_count,
            "brainPurchaseCount": figure.brain_purchase_count,
            "message": f"你向 {figure.name} 献上了一束花。",
        }
    )


@bp.post("/figures/<int:figure_id>/brain")
def buy_brain(figure_id):
    figure = Figure.query.filter_by(id=figure_id).one_or_none()
    if not figure:
        return jsonify({"error": "人物不存在。"}), 404

    allowed, retry_after = _consume_figure_action(action="brain")
    if not allowed:
        return jsonify({"error": "购买脑子太快了，请稍后再试。", "retryAfter": retry_after}), 429

    figure.brain_purchase_count += 1
    db.session.commit()

    return jsonify(
        {
            "id": figure.id,
            "flowerCount": figure.flower_count,
            "brainPurchaseCount": figure.brain_purchase_count,
            "message": f"已购买 {figure.name} 的脑子碎片 +1。",
        }
    )


@bp.get("/prayers")
def get_prayers():
    sort = request.args.get("sort", "latest")
    subject_slug = request.args.get("subject")
    page = _parse_positive_int(request.args.get("page"), default=1, minimum=1, maximum=10_000)
    page_size = _parse_positive_int(request.args.get("page_size"), default=20, minimum=1, maximum=50)

    query = Prayer.query.join(Subject).filter(Prayer.status == "approved")

    if subject_slug:
        query = query.filter(Subject.slug == subject_slug)

    if sort == "hot":
        age_hours = (func.julianday(func.current_timestamp()) - func.julianday(Prayer.created_at)) * 24.0
        pinned_bonus = case((Prayer.is_pinned.is_(True), 20), else_=0)
        score = Prayer.like_count * 2 + pinned_bonus - age_hours * 0.1
        query = query.order_by(score.desc(), Prayer.created_at.desc())
    else:
        query = query.order_by(Prayer.is_pinned.desc(), Prayer.created_at.desc())

    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return jsonify(
        {
            "items": [item.to_dict() for item in items],
            "pagination": {
                "page": page,
                "pageSize": page_size,
                "total": total,
            },
        }
    )


@bp.post("/prayers")
def create_prayer():
    data = request.get_json(silent=True) or {}

    subject_slug = (data.get("subject_slug") or "").strip()
    nickname = (data.get("nickname") or "").strip() or None
    content = (data.get("content") or "").strip()
    ack_disclaimer = _parse_ack_value(data.get("ack_disclaimer", False))

    if not ack_disclaimer:
        return jsonify({"error": "请先勾选已知悉声明。"}), 400

    subject = Subject.query.filter_by(slug=subject_slug).one_or_none()
    if not subject:
        return jsonify({"error": "学科不存在。"}), 400

    block_words = [item.word for item in SensitiveWord.query.filter_by(level="block").all()]
    valid, reason = validate_prayer_content(
        content=content,
        sensitive_words=block_words,
        max_length=current_app.config["PRAYER_MAX_LENGTH"],
    )
    if not valid:
        return jsonify({"error": reason}), 422

    actor_hash = build_actor_hash(_client_ip(), _client_ua())
    allowed, retry_after = consume_rate_limit(
        action="create_prayer",
        actor_hash=actor_hash,
        limit_count=current_app.config["PRAYER_RATE_LIMIT_COUNT"],
        window_seconds=current_app.config["PRAYER_RATE_LIMIT_WINDOW"],
    )

    if not allowed:
        return (
            jsonify(
                {
                    "error": "发布太快了，请稍后再试。",
                    "retryAfter": retry_after,
                }
            ),
            429,
        )

    prayer = Prayer(
        subject_id=subject.id,
        nickname=nickname,
        content=content,
        status="approved",
        ip_hash=sha256_text(_client_ip()),
        ua_hash=sha256_text(_client_ua()),
    )

    db.session.add(prayer)
    db.session.commit()

    return jsonify({"item": prayer.to_dict()}), 201


@bp.post("/prayers/<int:prayer_id>/like")
def like_prayer(prayer_id):
    prayer = Prayer.query.filter_by(id=prayer_id, status="approved").one_or_none()
    if prayer is None:
        return jsonify({"error": "祈祷不存在。"}), 404

    session_id = _ensure_session_id()

    allowed, retry_after = consume_rate_limit(
        action="like_prayer",
        actor_hash=sha256_text(session_id),
        limit_count=current_app.config["LIKE_RATE_LIMIT_COUNT"],
        window_seconds=current_app.config["LIKE_RATE_LIMIT_WINDOW"],
    )

    if not allowed:
        return (
            jsonify(
                {
                    "error": "点赞太频繁，请稍后再试。",
                    "retryAfter": retry_after,
                }
            ),
            429,
        )

    exists = PrayerLike.query.filter_by(prayer_id=prayer.id, session_id=session_id).one_or_none()
    if exists:
        return jsonify({"error": "你已经为这条祈祷点过赞了。"}), 409

    db.session.add(PrayerLike(prayer_id=prayer.id, session_id=session_id))
    prayer.like_count += 1
    db.session.commit()

    return jsonify({"id": prayer.id, "likeCount": prayer.like_count})
