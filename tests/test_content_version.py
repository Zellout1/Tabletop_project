import pytest
from sqlalchemy.exc import IntegrityError

from app.models import ContentEntry, ContentVersion


def create_content_entry(session, ruleset):
    entry = ContentEntry(
        name="Bulbasaur",
        slug="bulbasaur",
        ruleset=ruleset,
        content_type="pokemon_spices"
    )

    session.add(entry)
    session.commit()
    return entry


def create_content_version(entry, version_number, user, change_summary=None):
    first = ContentVersion(
        entry = entry,
        version_number=version_number,
        created_by=user.id,
    )

    if change_summary:
        first.change_summary=change_summary
    return first


def test_content_can_have_multiple_versions(session, user, ruleset):
    entry = create_content_entry(session, ruleset)

    first = create_content_version(entry, 1, user, "Inital Import")

    second = create_content_version(entry, 2, user,"Corrected spicies data")

    session.add_all([first, second])
    session.commit()

    assert len(entry.versions) == 2
    assert entry.versions[0].version_number == 1
    assert entry.versions[1].version_number == 2


def test_content_version_number_must_be_unique_per_entry(session, user, ruleset):
    entry = create_content_entry(session, ruleset)

    session.add(create_content_version(entry, 1, user))

    session.commit()

    session.add(create_content_version(entry, 1, user))

    with pytest.raises(IntegrityError):
        session.commit()
    session.rollback()


def test_content_version_number_must_be_positive(session, user, ruleset):
    entry = create_content_entry(session, ruleset)
    session.add(create_content_version(entry, 0, user))
    with pytest.raises(IntegrityError):
        session.commit()
    session.rollback()


