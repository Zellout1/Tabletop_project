from app.models import ContentEntry, ContentVersion
from app.systems.pta3.models import PokemonFamily, PokemonEvolution, PokemonSpecies
from tests.helpers import create_content_entry, create_content_version


def create_test_species(session, family, name, slug, stage):
    entry = create_content_entry(session, family.ruleset, name)

    version = create_content_version(session, entry, 1)

    species = PokemonSpecies(
        content_version_id=version.id,
        family=family,
        stage=stage,
        hp=30,
        attack=5,
        defense=3,
        special_attack=6,
        special_defense=8,
        speed=9
    )

    session.add(species)
    session.flush()

    return species

def test_family_relationship(session, ruleset):
    family = PokemonFamily(
        ruleset=ruleset,
        name="Bulbasaur",
        slug="bulbasuar",
        rarity="rare"
    )

    session.add(family)
    session.flush()

    bulbasaur = create_test_species(session, family, "Bulbasaur", "bulbasaur", 1)

    ivysaur = create_test_species(session, family, "Ivysaur", "ivysaur", 1)

    venosaur = create_test_species(session, family, "Venosaur", "venosaur", 1)

    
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
