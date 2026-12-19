import pytest

from datetime import datetime, timezone

from app.models import ContentEntry, Ruleset


def login(client, user):
    #Log a test user into the flask test client.
    with client.session_transaction() as session:
        session["_user_id"] = str(user.id)
        session["_fresh"] = True




def create_content(session, ruleset, name, owner_id=None, archived_at=None):
    #Create a content enntry for testing
    entry = ContentEntry(
        name = name,
        slug = name.lower().replace(" ","-"),
        content_type = "test",
        ruleset_id = ruleset.id,
        owner_id = owner_id,
        archived_at = archived_at
    )

    session.add(entry)
    session.commit()

    return entry

def test_content_requires_authentichation(app):
    client = app.test_client()

    response = client.get("/api/v1/content")

    assert response.status_code == 401

def test_content_returns_own_entries(app, user, ruleset, session):
    client = app.test_client()
    login(client, user)

    entry = create_content(
        session,
        ruleset,
        "My Content",
        owner_id=user.id
    )

    respone = client.get("/api/v1/content")
    data = respone.get_json()

    assert respone.status_code == 200
    assert data["count"] == 1
    assert data["items"][0]["id"] == entry.id
    assert data["items"][0]["name"] == "My Content"


def test_content_returns_system_entries(app, user, ruleset, session):
    client = app.test_client()
    login(client, user)

    entry = create_content(
        session,
        ruleset,
        "System Content",
    )


    respone = client.get("/api/v1/content")
    data = respone.get_json()

    assert respone.status_code == 200
    assert data["count"] == 1
    assert data["items"][0]["id"] == entry.id
    assert data["items"][0]["name"] == "System Content"


def test_content_does_not_return_other_users_entries(app, user, second_user, ruleset, session):
    client = app.test_client()
    login(client, user)

    entry = create_content(
        session,
        ruleset,
        "Someone Elses Content",
        owner_id=second_user.id
    )

    respone = client.get("/api/v1/content")
    data = respone.get_json()

    assert respone.status_code == 200
    assert data["count"] == 0
    assert data["items"] == []


def test_content_does_not_return_archived_content(app, user, ruleset, session):
    client = app.test_client()
    login(client, user)

    entry = create_content(
        session,
        ruleset,
        "Archived Content",
        owner_id=user.id,
        archived_at=datetime.now(timezone.utc)
    )

    respone = client.get("/api/v1/content")
    data = respone.get_json()

    assert respone.status_code == 200
    assert data["count"] == 0
    assert data["items"] == []

