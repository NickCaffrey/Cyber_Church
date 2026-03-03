from flask import Blueprint, current_app, redirect, render_template, request, session, url_for


bp = Blueprint("admin_auth", __name__, url_prefix="/admin")


def _safe_next_url(value: str) -> str:
    if value and value.startswith("/") and not value.startswith("//"):
        return value
    return url_for("admin.index")


@bp.route("/login", methods=["GET", "POST"])
def admin_login():
    error = ""
    next_url = _safe_next_url(request.args.get("next"))

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        next_url = _safe_next_url(request.form.get("next"))

        if (
            username == current_app.config["ADMIN_USERNAME"]
            and password == current_app.config["ADMIN_PASSWORD"]
        ):
            session["admin_logged_in"] = True
            return redirect(next_url)

        error = "账号或密码错误。"

    return render_template("admin/login.html", error=error, next_url=next_url)


@bp.route("/logout")
def admin_logout():
    session.pop("admin_logged_in", None)
    return redirect(url_for("pages.index"))
