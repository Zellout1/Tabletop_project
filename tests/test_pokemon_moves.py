import pytest
from sqlalchemy.exc import IntegrityError


from tests.helpers import create_test_move
from app.systems.pta3.models import PokemonType, PokemonSpeciesMove






def test_species_can_have_multiple_moves(session, bulbasaur, ruleset):
    grass = PokemonType.query.filter_by(type_="Grass").first()


    tackle = create_test_move(session, ruleset, "Tackle", grass)
    vine_whip = create_test_move(session, ruleset, "Vine_Whip", grass)

    bulbasaur.species_moves.extend([
        PokemonSpeciesMove(
            pokemon_move=tackle,
            move_category="standard",
            display_order=1
        ),
        PokemonSpeciesMove(
            pokemon_move=vine_whip,
            move_category="standard",
            display_order=2
        )
    ])

    
    session.flush()

    assert len(bulbasaur.species_moves) == 2
    assert bulbasaur.species_moves[0].pokemon_move is tackle

def test_same_move_in_different_categories(session, bulbasaur, ruleset):
    grass = PokemonType.query.filter_by(type_="Grass").first()
    tackle = create_test_move(session, ruleset, "Tackle", grass)

    bulbasaur.species_moves.extend([
            PokemonSpeciesMove(
                pokemon_move=tackle,
                move_category="standard",
                display_order=1
            ),
            PokemonSpeciesMove(
                pokemon_move=tackle,
                move_category="signature",
                display_order=1
            )
        ])
    assert len(bulbasaur.species_moves) == 2

def test_duplication_prevention(session, bulbasaur, ruleset):
    grass = PokemonType.query.filter_by(type_="Grass").first()
    tackle = create_test_move(session, ruleset, "Tackle", grass)

    bulbasaur.species_moves.extend([
            PokemonSpeciesMove(
                pokemon_move=tackle,
                move_category="standard",
                display_order=1
            ),
            PokemonSpeciesMove(
                pokemon_move=tackle,
                move_category="standard",
                display_order=2
            )
        ])

    with pytest.raises(IntegrityError):
        session.flush()


def test_invalid_categories(session, bulbasaur, ruleset):
    grass = PokemonType.query.filter_by(type_="Grass").first()
    tackle = create_test_move(session, ruleset, "Tackle", grass)

    bulbasaur.species_moves.extend([
            PokemonSpeciesMove(
                pokemon_move=tackle,
                move_category="invalid",
                display_order=1
            )
        ])

    with pytest.raises(IntegrityError):
        session.flush()


def test_invalid_display_order(session, bulbasaur, ruleset):
    grass = PokemonType.query.filter_by(type_="Grass").first()
    tackle = create_test_move(session, ruleset, "Tackle", grass)

    bulbasaur.species_moves.extend([
            PokemonSpeciesMove(
                pokemon_move=tackle,
                move_category="standard",
                display_order=0
            ),
            PokemonSpeciesMove(
                pokemon_move=tackle,
                move_category="standard",
                display_order=0
            )
        ])

    with pytest.raises(IntegrityError):
        session.flush()