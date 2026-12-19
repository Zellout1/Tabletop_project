import pytest
import os


from sqlalchemy import URL

from app import create_app
from app.extensions import db
from app.models import User, Ruleset
from app.systems.pta3.seed import seed_bulbasaur



@pytest.fixture
def app():
    test_config= {
        "TESTING":True,
        "SQLALCHEMY_DATABASE_URI": URL.create(
            drivername="postgresql+psycopg",
            username=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "5433")),
            database="tabletop_test"
        ),
        "WTF_CSRF_ENABLED":False,
    }

    app = create_app(test_config)

    with app.app_context():
        assert db.engine.url.database == "tabletop_test", ("Tests must never run against the development database!")

    with app.app_context():
        db.create_all()

        yield app

        db.session.remove()

        db.drop_all()

@pytest.fixture
def bulbasaur(session):
    ruleset = Ruleset(
        key="pta3",
        name="Pokémon Tabletop Adventures 3"
    )
    session.add(ruleset)
    session.commit()

    return seed_bulbasaur()

@pytest.fixture
def session(app):
    return db.session




@pytest.fixture
def user(session):
    user = User(
        username = "test_user",
        email="test_user@example.com",
        password_hash="test-only-placeholder"
    )

    session.add(user)
    session.commit()

    return user


@pytest.fixture
def second_user(session):
    user = User(
        username = "second_user",
        email="second_user@example.com",
        password_hash="test-only-placeholder"
    )

    session.add(user)
    session.commit()

    return user


@pytest.fixture
def ruleset(session):
    ruleset = Ruleset(
        key="test_ruleset",
        name="Test Ruleset"
    )

    session.add(ruleset)
    session.commit()

    return ruleset




