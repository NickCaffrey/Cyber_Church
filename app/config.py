import os


class BaseConfig:
    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-in-production")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///cyber_altar.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "cyberchurch")

    PRAYER_RATE_LIMIT_COUNT = int(os.getenv("PRAYER_RATE_LIMIT_COUNT", "1"))
    PRAYER_RATE_LIMIT_WINDOW = int(os.getenv("PRAYER_RATE_LIMIT_WINDOW", "60"))
    LIKE_RATE_LIMIT_COUNT = int(os.getenv("LIKE_RATE_LIMIT_COUNT", "3"))
    LIKE_RATE_LIMIT_WINDOW = int(os.getenv("LIKE_RATE_LIMIT_WINDOW", "10"))
    FLOWER_RATE_LIMIT_COUNT = int(os.getenv("FLOWER_RATE_LIMIT_COUNT", "6"))
    FLOWER_RATE_LIMIT_WINDOW = int(os.getenv("FLOWER_RATE_LIMIT_WINDOW", "30"))
    BRAIN_RATE_LIMIT_COUNT = int(os.getenv("BRAIN_RATE_LIMIT_COUNT", "3"))
    BRAIN_RATE_LIMIT_WINDOW = int(os.getenv("BRAIN_RATE_LIMIT_WINDOW", "30"))

    PRAYER_MAX_LENGTH = int(os.getenv("PRAYER_MAX_LENGTH", "300"))


class TestingConfig(BaseConfig):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False
