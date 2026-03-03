from datetime import datetime

from .extensions import db


class Subject(db.Model):
    __tablename__ = "subjects"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(64), unique=True, nullable=False, index=True)
    name_zh = db.Column(db.String(64), nullable=False)
    theme_color = db.Column(db.String(16), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    figures = db.relationship("Figure", backref="subject", lazy=True, cascade="all, delete-orphan")
    prayers = db.relationship("Prayer", back_populates="subject", lazy=True)

    def to_dict(self):
        return {
            "slug": self.slug,
            "nameZh": self.name_zh,
            "themeColor": self.theme_color,
            "figureCount": len(self.figures),
        }


class Figure(db.Model):
    __tablename__ = "figures"

    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable=False, index=True)
    name = db.Column(db.String(120), nullable=False)
    title = db.Column(db.String(120), nullable=False)
    bio_short = db.Column(db.String(255), nullable=False)
    avatar_url = db.Column(db.String(255), nullable=True)
    flower_count = db.Column(db.Integer, nullable=False, default=0)
    brain_purchase_count = db.Column(db.Integer, nullable=False, default=0)

    def to_dict(self):
        return {
            "id": self.id,
            "subjectSlug": self.subject.slug if self.subject else "",
            "name": self.name,
            "title": self.title,
            "bioShort": self.bio_short,
            "avatarUrl": self.avatar_url,
            "flowerCount": self.flower_count,
            "brainPurchaseCount": self.brain_purchase_count,
        }


class Prayer(db.Model):
    __tablename__ = "prayers"

    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable=False, index=True)
    nickname = db.Column(db.String(60), nullable=True)
    content = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="approved", index=True)
    is_pinned = db.Column(db.Boolean, nullable=False, default=False, index=True)
    like_count = db.Column(db.Integer, nullable=False, default=0)
    ip_hash = db.Column(db.String(64), nullable=False, index=True)
    ua_hash = db.Column(db.String(64), nullable=False, index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    subject = db.relationship("Subject", back_populates="prayers")
    likes = db.relationship("PrayerLike", backref="prayer", lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "subjectSlug": self.subject.slug if self.subject else "",
            "subjectName": self.subject.name_zh if self.subject else "",
            "nickname": self.nickname or "匿名考生",
            "content": self.content,
            "status": self.status,
            "isPinned": self.is_pinned,
            "likeCount": self.like_count,
            "createdAt": self.created_at.isoformat(),
        }


class PrayerLike(db.Model):
    __tablename__ = "prayer_likes"
    __table_args__ = (db.UniqueConstraint("prayer_id", "session_id", name="uq_prayer_session"),)

    id = db.Column(db.Integer, primary_key=True)
    prayer_id = db.Column(db.Integer, db.ForeignKey("prayers.id"), nullable=False, index=True)
    session_id = db.Column(db.String(128), nullable=False, index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class SensitiveWord(db.Model):
    __tablename__ = "sensitive_words"

    id = db.Column(db.Integer, primary_key=True)
    word = db.Column(db.String(64), unique=True, nullable=False, index=True)
    level = db.Column(db.String(16), nullable=False, default="block")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class RateLimit(db.Model):
    __tablename__ = "rate_limits"

    id = db.Column(db.Integer, primary_key=True)
    action = db.Column(db.String(64), nullable=False, index=True)
    actor_hash = db.Column(db.String(64), nullable=False, index=True)
    window_start = db.Column(db.DateTime, nullable=False)
    count = db.Column(db.Integer, nullable=False, default=0)

    __table_args__ = (db.UniqueConstraint("action", "actor_hash", name="uq_rate_limit_action_actor"),)
