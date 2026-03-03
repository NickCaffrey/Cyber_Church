from flask import Flask

from .admin import init_admin
from .config import BaseConfig
from .db_compat import ensure_sqlite_compat_columns
from .extensions import db
from .seed import seed_all


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(BaseConfig)

    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    from .routes.admin_auth import bp as admin_auth_bp
    from .routes.api import bp as api_bp
    from .routes.pages import bp as pages_bp

    app.register_blueprint(pages_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(admin_auth_bp)

    init_admin(app)

    with app.app_context():
        db.create_all()
        ensure_sqlite_compat_columns()
        seed_all()

    @app.cli.command("seed")
    def seed_command():
        """Seed default subjects and sensitive words."""
        seed_all()
        print("Seeded default data.")

    return app
