
import pytest

from app.models import Ruleset
from app.systems.pta3.seed import seed_bulbasaur



def login(client, user):
    #Log a test user into the flask test client.
    with client.session_transaction() as session:
        session["_user_id"] = str(user.id)
        session["_fresh"] = True


@pytest.fixture
def bulbasaur(session):
    ruleset = Ruleset(
        key="pta3",
        name="Pokémon Tabletop Adventures 3"
    )
    session.add(ruleset)
    session.commit()

    return seed_bulbasaur()





def test_get_pokemon_requires_authentication(app):
    client = app.test_client()
    response = client.get("/api/v1/pokemon/bulbasaur")

    assert response.status_code == 401


def test_get_pokemon_returns_species(app, user, bulbasaur):
    client = app.test_client()
    login(client, user)

    response = client.get("/api/v1/pokemon/bulbasaur")

    assert response.status_code == 200

    data = response.get_json()

    assert data["name"] == "Bulbasaur"
    assert data["family"] == "Bulbasaur"
    assert data["types"]["primary"] == "Grass"
    assert data["types"]["secondary"] == "Poison"

    assert data["stats"]["hp"] == 30
    assert data["stats"]["attack"] == 5
    assert data["stats"]["special_attack"] == 7

    assert data["biology"]["size"] == "Small"


def test_get_pokemon_returns_404_for_unknown_species(app, user):
    client = app.test_client()
    login(client, user)

    response = client.get("/api/v1/pokemon/not-a-pokemon")

    assert response.status_code == 404
