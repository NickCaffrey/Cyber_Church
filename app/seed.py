from .constants import DEFAULT_SENSITIVE_WORDS, SUBJECT_SEED_DATA
from .extensions import db
from .models import Figure, SensitiveWord, Subject


def _iter_figure_seed(subject_data):
    for item in subject_data["figures"]:
        # Backward compatibility: support old 3-item tuples.
        if len(item) == 3:
            name, title, bio_short = item
            avatar_url = None
        else:
            name, title, bio_short, avatar_url = item
        yield name, title, bio_short, avatar_url


def seed_subjects_and_figures():
    if Subject.query.count() == 0:
        for subject_data in SUBJECT_SEED_DATA:
            subject = Subject(
                slug=subject_data["slug"],
                name_zh=subject_data["name_zh"],
                theme_color=subject_data["theme_color"],
            )
            db.session.add(subject)
            db.session.flush()

            for name, title, bio_short, avatar_url in _iter_figure_seed(subject_data):
                db.session.add(
                    Figure(
                        subject_id=subject.id,
                        name=name,
                        title=title,
                        bio_short=bio_short,
                        avatar_url=avatar_url,
                        flower_count=0,
                        brain_purchase_count=0,
                    )
                )

        db.session.commit()
        return

    updated = False
    subject_map = {item.slug: item for item in Subject.query.all()}

    for subject_data in SUBJECT_SEED_DATA:
        subject = subject_map.get(subject_data["slug"])
        if not subject:
            subject = Subject(
                slug=subject_data["slug"],
                name_zh=subject_data["name_zh"],
                theme_color=subject_data["theme_color"],
            )
            db.session.add(subject)
            db.session.flush()
            subject_map[subject.slug] = subject
            updated = True

        if subject.name_zh != subject_data["name_zh"]:
            subject.name_zh = subject_data["name_zh"]
            updated = True

        if subject.theme_color != subject_data["theme_color"]:
            subject.theme_color = subject_data["theme_color"]
            updated = True

        figure_map = {item.name: item for item in Figure.query.filter_by(subject_id=subject.id).all()}

        for name, title, bio_short, avatar_url in _iter_figure_seed(subject_data):
            figure = figure_map.get(name)
            if not figure:
                db.session.add(
                    Figure(
                        subject_id=subject.id,
                        name=name,
                        title=title,
                        bio_short=bio_short,
                        avatar_url=avatar_url,
                        flower_count=0,
                        brain_purchase_count=0,
                    )
                )
                updated = True
                continue

            if figure.title != title:
                figure.title = title
                updated = True

            if figure.bio_short != bio_short:
                figure.bio_short = bio_short
                updated = True

            if avatar_url and figure.avatar_url != avatar_url:
                figure.avatar_url = avatar_url
                updated = True

            if figure.flower_count is None:
                figure.flower_count = 0
                updated = True

            if figure.brain_purchase_count is None:
                figure.brain_purchase_count = 0
                updated = True

    if updated:
        db.session.commit()


def seed_sensitive_words():
    existing_words = {item.word for item in SensitiveWord.query.all()}

    inserted = False
    for word in DEFAULT_SENSITIVE_WORDS:
        if word not in existing_words:
            db.session.add(SensitiveWord(word=word, level="block"))
            inserted = True

    if inserted:
        db.session.commit()


def seed_all():
    seed_subjects_and_figures()
    seed_sensitive_words()
