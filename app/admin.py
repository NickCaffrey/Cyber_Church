from flask import redirect, request, session, url_for
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView

from .extensions import db
from .models import Figure, Prayer, SensitiveWord, Subject


class SecureModelView(ModelView):
    can_view_details = True
    page_size = 30

    def is_accessible(self):
        return bool(session.get("admin_logged_in"))

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for("admin_auth.admin_login", next=request.url))


class PrayerAdminView(SecureModelView):
    column_list = (
        "id",
        "subject",
        "nickname",
        "content",
        "status",
        "is_pinned",
        "like_count",
        "created_at",
    )
    column_filters = ("status", "is_pinned", "subject.slug")
    form_choices = {
        "status": [
            ("approved", "approved"),
            ("hidden", "hidden"),
        ]
    }


class SubjectAdminView(SecureModelView):
    can_delete = False
    column_list = ("id", "slug", "name_zh", "theme_color", "created_at")


class FigureAdminView(SecureModelView):
    can_delete = False
    column_list = (
        "id",
        "subject",
        "name",
        "title",
        "avatar_url",
        "flower_count",
        "brain_purchase_count",
    )


class SensitiveWordAdminView(SecureModelView):
    column_list = ("id", "word", "level", "created_at")
    form_choices = {"level": [("block", "block"), ("review", "review")]}


def init_admin(app):
    admin = Admin(
        app,
        name="Cyber Altar Admin",
        template_mode="bootstrap4",
        url="/admin",
        endpoint="admin",
    )

    admin.add_view(PrayerAdminView(Prayer, db.session, category="Content"))
    admin.add_view(SensitiveWordAdminView(SensitiveWord, db.session, category="Content"))
    admin.add_view(SubjectAdminView(Subject, db.session, category="Catalog"))
    admin.add_view(FigureAdminView(Figure, db.session, category="Catalog"))

    return admin
