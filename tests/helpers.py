from app.models import ContentEntry, ContentVersion
from app.systems.pta3.models import PokemonSpecies, PokemonMove






def create_content_entry(session, ruleset, name, owner_id=None, archived_at=None):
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


def create_content_version(session, entry, version_number=1, user=None, change_summary=None):
    version = ContentVersion(
        entry = entry,
        version_number=version_number,
        created_by=user.id if user else None,
    )

    session.add(version)
    session.flush()
        
    return version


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

def create_test_move(session, ruleset, name, pokemon_type):
    entry = create_content_entry(session, ruleset, name)

    version = create_content_version(session, entry, 1)

    move = PokemonMove(
        content_version_id = version.id,
        type_id = pokemon_type.id,
        attack_type="attack",
        frequency="at_will",
        range_type="melee",
        damage_die_size=6,
        damage_die_count=1
    )

    session.add(move)
    session.flush()

    return move

