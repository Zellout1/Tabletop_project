
import pytest

from app.models import Ruleset, ContentEntry, ContentVersion
from tests.helpers import create_content_entry, create_content_version, create_test_species, create_pokemon_test_family



def login(client, user):
    #Log a test user into the flask test client.
    with client.session_transaction() as session:
        session["_user_id"] = str(user.id)
        session["_fresh"] = True








def test_get_pokemon_requires_authentication(app):
    client = app.test_client()
    response = client.get("/api/v1/pta3/pokemon/bulbasaur")

    assert response.status_code == 401


def test_get_pokemon_returns_species(app, user, bulbasaur):
    client = app.test_client()
    login(client, user)

    response = client.get("/api/v1/pta3/pokemon/bulbasaur")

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

    response = client.get("/api/v1/pta3/pokemon/not-a-pokemon")

    assert response.status_code == 404


def test_get_pokemon_catalogue_returns_species(app, user, bulbasaur):
    client = app.test_client()
    login(client, user)

    response = client.get("/api/v1/pta3/pokemon")

    assert response.status_code == 200

    data = response.get_json()

    assert data["pagination"]["total"] == 1
    assert data["pokemon"][0]["name"] == "Bulbasaur"
    assert data["pokemon"][0]["types"]["primary"] == "Grass"


def test_get_pokemon_catalogue_returns_searched_species(app, user, bulbasaur):
    client = app.test_client()
    login(client, user)

    response = client.get("/api/v1/pta3/pokemon?q=bulba")

    assert response.status_code == 200

    data = response.get_json()

    assert data["pagination"]["total"] == 1
    assert data["pokemon"][0]["name"] == "Bulbasaur"
    assert data["pokemon"][0]["types"]["primary"] == "Grass"


def test_get_pokemon_catalogue_returns_empty_search(app, user, bulbasaur):
    client = app.test_client()
    login(client, user)

    response = client.get("/api/v1/pta3/pokemon?q=taco")
    assert response.status_code == 200
    data = response.get_json()


    assert data["pagination"]["total"] == 0
    assert data["pokemon"] == []


def test_only_returns_newest_pokemon_version(app, user, session, ruleset, bulbasaur):
    client = app.test_client()
    login(client, user)

    original_version = session.get(ContentVersion, bulbasaur.content_version_id)
    entry = original_version.entry

    latest_version = create_content_version(session, entry, 2)

    create_test_species(session, bulbasaur.family, 2, latest_version, 35)


    response = client.get("/api/v1/pta3/pokemon")
    assert response.status_code == 200
    data = response.get_json()
    print(data)

    assert data["pagination"]["total"] == 1
    assert data["pokemon"][0]["name"] == "Bulbasaur"

    # Stage 2 is our marker that version 2 was selected.
    assert data["pokemon"][0]["stage"] == 2 


    


    


    