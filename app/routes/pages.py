import random

from flask import Blueprint, abort, render_template, request

from ..constants import CATEGORY_FLOAT_LINES, CATEGORY_NODES, ORACLE_LINES, SUBJECT_MENU
from ..figure_bios import get_bio_paragraphs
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


def build_subject_hub_payload():
    subject_map = {item.slug: item for item in Subject.query.order_by(Subject.id.asc()).all()}
    course_count_map = {}
    for node in CATEGORY_NODES:
        slug = node.get("subject_slug")
        if not slug:
            continue
        course_count_map[slug] = course_count_map.get(slug, 0) + 1

    result = []
    for item in SUBJECT_MENU:
        result.append(
            {
                "slug": item["slug"],
                "label": item["label"],
                "course_count": course_count_map.get(item["slug"], 0),
                "enabled": item["slug"] in subject_map and course_count_map.get(item["slug"], 0) > 0,
            }
        )
    return result


def _pick_founder(figures, figure_names):
    if not figures:
        return None

    for target_name in figure_names:
        candidate = next((item for item in figures if item.name == target_name and item.avatar_url), None)
        if candidate:
            return candidate

    for target_name in figure_names:
        candidate = next((item for item in figures if item.name == target_name), None)
        if candidate:
            return candidate

    return next((item for item in figures if item.avatar_url), figures[0])


def build_category_payload(subject_slug=None):
    subject_map = {item.slug: item for item in Subject.query.order_by(Subject.id.asc()).all()}
    categories = []

    for node in CATEGORY_NODES:
        node_subject_slug = node.get("subject_slug")
        if not node_subject_slug:
            continue
        if subject_slug and node_subject_slug != subject_slug:
            continue

        subject = subject_map.get(node_subject_slug)
        subjects = [subject] if subject else []
        figures = list(subject.figures) if subject else []
        founder = _pick_founder(figures, node.get("figure_names", []))

        categories.append(
            {
                "slug": node["slug"],
                "label": node["label"],
                "subject_slug": node_subject_slug,
                "subjects": subjects,
                "subject_names": [item.name_zh for item in subjects],
                "figure_names": node.get("figure_names", []),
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
    subjects = build_subject_hub_payload()
    return render_template("index.html", subjects=subjects)


@bp.route("/subject/<subject_slug>/courses")
def subject_courses(subject_slug):
    subject = get_subject_or_404(subject_slug)
    courses = build_category_payload(subject_slug=subject_slug)
    if not courses:
        abort(404)
    return render_template("subject_courses.html", subject=subject, courses=courses)


@bp.route("/node/<category_slug>")
def node_founder(category_slug):
    category = get_category_or_404(category_slug)
    founder = category["founder"]
    if founder is None:
        abort(404)

    return render_template("node_founder.html", category=category, founder=founder)


@bp.route("/node/<category_slug>/intro")
def figure_intro(category_slug):
    category = get_category_or_404(category_slug)
    founder = category["founder"]
    if founder is None:
        abort(404)

    bio_paragraphs = get_bio_paragraphs(
        founder.name,
        founder.title,
        founder.bio_short,
    )

    return render_template(
        "figure_intro.html",
        category=category,
        founder=founder,
        bio_paragraphs=bio_paragraphs,
    )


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
