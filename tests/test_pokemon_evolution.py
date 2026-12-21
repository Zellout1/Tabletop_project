from app.models import ContentEntry, ContentVersion
from app.systems.pta3.models import PokemonFamily, PokemonEvolution, PokemonSpecies
from tests.helpers import create_content_entry, create_content_version, create_test_species




def test_family_relationship(session, ruleset):
    family = PokemonFamily(
        ruleset=ruleset,
        name="Bulbasaur",
        slug="bulbasuar",
        rarity="rare"
    )

    session.add(family)
    session.flush()

    entry = create_content_entry(session, ruleset, "Bulbasaur", "pokemon_species")
    version = create_content_version(session, entry, 1)
    bulbasaur = create_test_species(session, family, 1, version, 30)
    

    entry = create_content_entry(session, ruleset, "Ivysaur", "pokemon_species")
    version = create_content_version(session, entry, 1)
    ivysaur = create_test_species(session, family, 1, version, 30)

    entry = create_content_entry(session, ruleset, "Venosaur", "pokemon_species")
    version = create_content_version(session, entry, 1)
    venosaur = create_test_species(session, family, 1, version, 30)
   
    
    session.add_all([
        PokemonEvolution(
            from_species = bulbasaur,
            to_species = ivysaur
        ),
        PokemonEvolution(
            from_species = ivysaur,
            to_species = venosaur
        )
        ])

    session.flush()

    assert bulbasaur.evolutions[0].to_species == ivysaur
    assert ivysaur.evolutions[0].to_species == venosaur

    assert ivysaur.evolved_from[0].from_species == bulbasaur
    assert venosaur.evolved_from[0].from_species == ivysaur

    assert len(bulbasaur.evolved_from) == 0
    assert len(venosaur.evolutions) == 0
