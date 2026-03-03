import random

from flask import Blueprint, abort, render_template, request

from ..constants import CATEGORY_FLOAT_LINES, CATEGORY_NODES, ORACLE_LINES
from ..models import Figure, Subject


bp = Blueprint("pages", __name__)


def get_subject_or_404(subject_slug: str):
    subject = Subject.query.filter_by(slug=subject_slug).one_or_none()
    if subject is None:
        abort(404)
    return subject


def get_figure_or_404(subject_id: int, figure_id: int):
    figure = Figure.query.filter_by(id=figure_id, subject_id=subject_id).one_or_none()
    if figure is None:
        abort(404)
    return figure


def build_category_payload():
    subject_map = {item.slug: item for item in Subject.query.order_by(Subject.id.asc()).all()}
    categories = []

    for node in CATEGORY_NODES:
        subjects = [subject_map[slug] for slug in node["subject_slugs"] if slug in subject_map]

        figures = []
        for subject in subjects:
            figures.extend(subject.figures)

        founder = next((item for item in figures if item.avatar_url), None)
        if founder is None and figures:
            founder = figures[0]

        categories.append(
            {
                "slug": node["slug"],
                "label": node["label"],
                "subjects": subjects,
                "subject_names": [subject.name_zh for subject in subjects],
                "founder": founder,
            }
        )

    return categories


def get_category_or_404(category_slug: str):
    for category in build_category_payload():
        if category["slug"] == category_slug:
            return category
    abort(404)


@bp.route("/")
def index():
    categories = build_category_payload()
    return render_template("index.html", categories=categories)


@bp.route("/node/<category_slug>")
def node_founder(category_slug):
    category = get_category_or_404(category_slug)
    founder = category["founder"]
    if founder is None:
        abort(404)

    return render_template("node_founder.html", category=category, founder=founder)


@bp.route("/altar-core/<category_slug>")
def altar_core(category_slug):
    category = get_category_or_404(category_slug)
    founder = category["founder"]
    if founder is None:
        abort(404)

    float_lines = CATEGORY_FLOAT_LINES.get(category_slug, CATEGORY_FLOAT_LINES["default"])

    return render_template(
        "altar_core.html",
        category=category,
        founder=founder,
        float_lines=float_lines,
    )


@bp.route("/altar/<subject_slug>")
def altar(subject_slug):
    subject = get_subject_or_404(subject_slug)
    oracle = random.choice(ORACLE_LINES.get(subject_slug, ["今天也请继续努力。"]))
    return render_template("altar.html", subject=subject, oracle=oracle)


@bp.route("/altar/<subject_slug>/figure/<int:figure_id>")
def figure_detail(subject_slug, figure_id):
    subject = get_subject_or_404(subject_slug)
    figure = get_figure_or_404(subject.id, figure_id)
    return render_template("figure_detail.html", subject=subject, figure=figure)


@bp.route("/wall")
def wall():
    subjects = Subject.query.order_by(Subject.id.asc()).all()
    return render_template("wall.html", subjects=subjects)


@bp.route("/pray/new")
def pray_new():
    subject_slug = request.args.get("subject", "")
    selected_subject = Subject.query.filter_by(slug=subject_slug).one_or_none()
    subjects = Subject.query.order_by(Subject.id.asc()).all()

    if selected_subject is None and subjects:
        selected_subject = subjects[0]

    return render_template(
        "pray_new.html",
        subjects=subjects,
        selected_subject=selected_subject,
    )


@bp.route("/about")
def about():
    return render_template("about.html")
