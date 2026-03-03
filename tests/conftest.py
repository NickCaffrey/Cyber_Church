import pytest

from app import create_app
from app.extensions import db


@pytest.fixture()
def app(tmp_path):
    db_file = tmp_path / "test.db"
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_file}",
            "SECRET_KEY": "test-secret",
            "PRAYER_RATE_LIMIT_COUNT": 1,
            "PRAYER_RATE_LIMIT_WINDOW": 60,
            "LIKE_RATE_LIMIT_COUNT": 3,
            "LIKE_RATE_LIMIT_WINDOW": 10,
        }
    )

    with app.app_context():
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()
