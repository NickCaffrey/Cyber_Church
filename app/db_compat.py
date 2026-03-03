from sqlalchemy import inspect, text

from .extensions import db


def _column_names(table_name: str) -> set[str]:
    inspector = inspect(db.engine)
    return {item["name"] for item in inspector.get_columns(table_name)}


def ensure_sqlite_compat_columns() -> None:
    """Apply lightweight SQLite ALTER TABLE updates for additive columns.

    This keeps local development DBs compatible without a full migration tool.
    """
    if db.engine.dialect.name != "sqlite":
        return

    figure_columns = _column_names("figures")

    with db.engine.begin() as conn:
        if "flower_count" not in figure_columns:
            conn.execute(text("ALTER TABLE figures ADD COLUMN flower_count INTEGER NOT NULL DEFAULT 0"))
        if "brain_purchase_count" not in figure_columns:
            conn.execute(text("ALTER TABLE figures ADD COLUMN brain_purchase_count INTEGER NOT NULL DEFAULT 0"))
