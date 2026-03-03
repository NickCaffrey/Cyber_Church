import hashlib
from datetime import datetime, timedelta

from ..extensions import db
from ..models import RateLimit


def sha256_text(value: str) -> str:
    return hashlib.sha256((value or "").encode("utf-8")).hexdigest()


def build_actor_hash(ip: str, user_agent: str) -> str:
    return sha256_text(f"{ip}|{user_agent}")


def consume_rate_limit(action: str, actor_hash: str, limit_count: int, window_seconds: int) -> tuple[bool, int]:
    now = datetime.utcnow()
    record = RateLimit.query.filter_by(action=action, actor_hash=actor_hash).one_or_none()

    if record is None:
        record = RateLimit(
            action=action,
            actor_hash=actor_hash,
            window_start=now,
            count=1,
        )
        db.session.add(record)
        db.session.commit()
        return True, 0

    elapsed = now - record.window_start
    if elapsed >= timedelta(seconds=window_seconds):
        record.window_start = now
        record.count = 1
        db.session.commit()
        return True, 0

    if record.count >= limit_count:
        retry_after = max(1, int(window_seconds - elapsed.total_seconds()))
        return False, retry_after

    record.count += 1
    db.session.commit()
    return True, 0
