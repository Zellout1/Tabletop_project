import pytest
from sqlalchemy.exc import IntegrityError

from app.models import ContentSource



def test_content_source_table_exists(app):
    from sqlalchemy import inspect
    from app.extensions import db

    inspector = inspect(db.engine)

    assert "content_sources" in inspector.get_table_names()




def test_create_content_source(session):
    source = ContentSource(
        name = "Player's Handbook",
        source_type = "licensed_publication",
        publisher="Wizards of the Coast",
        publication="Dungeons & Dragons",
        distribution_status="restricted"
    )

    session.add(source)
    session.commit()

    saved_source = session.get(ContentSource, source.id)

    assert saved_source is not None
    assert saved_source.name == "Player's Handbook"
    assert saved_source.source_type == "licensed_publication"
    assert saved_source.publisher =="Wizards of the Coast"
    assert saved_source.distribution_status =="restricted"



def test_content_source_defaults(session):
    source = ContentSource(
        name = "My Homebrew",
        source_type = "homebrew"
    )

    session.add(source)
    session.commit()

    assert source.distribution_status == "unknown"



@pytest.mark.parametrize(
    "field,value",
    [
        ("name", ""),
        ("name", "   "),
        ("source_type", "Something_invalid"),
        ("distribution_status", "Something_invalid"),
    ],
)

def test_content_source_rejects_invalid_values(session, field, value):
    source = ContentSource(
        name="Valid source",
        source_type = "homebrew"
    )

    setattr(source, field, value)

    session.add(source)

    with pytest.raises(IntegrityError):
        session.commit()

    session.rollback()

def test_content_source_user_relationships(session, user):
    source = ContentSource(
        name = "My Homebrew",
        source_type = "homebrew",
        owner=user,
        creator=user
    )

    session.add(source)
    session.commit()

    assert source.owner == user
    assert source.creator == user

    assert source in user.owned_content_sources
    assert source in user.created_content_sources


def test_content_source_ownership_transfer(session, user, second_user):
    source = ContentSource(
        name="My Homebrew",
        source_type="homebrew",
        owner=user,
        creator=user,
    )

    session.add(source)
    session.commit()

    # Transfer ownership
    source.owner = second_user
    session.commit()

    assert source.owner == second_user
    assert source.creator == user

    assert source in second_user.owned_content_sources
    assert source in user.created_content_sources

    assert source not in user.owned_content_sources