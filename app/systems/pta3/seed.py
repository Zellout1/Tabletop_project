from app.extensions import db


from app.models import ContentEntry, ContentVersion, Ruleset
from app.systems.pta3.models import PokemonFamily, PokemonSpecies, PokemonType, PokemonSpeciesType



POKEMON_TYPES=[
    "Normal",
    "Grass",
    "Fire",
    "Water",
    "Electric",
    "Bug",
    "Flying",
    "Rock",
    "Poison",
    "Ground",
    "Ice",
    "Fighting",
    "Psychic",
    "Ghost",
    "Dragon",
    "Dark",
    "Steel",
    "Fairy", 
]

def seed_pokemon_types():
    #Create any missing pokemon types

    for name in POKEMON_TYPES:
        #checks if type already exists
        db_type = PokemonType.query.filter_by(type_=name).first()

        if db_type is None:
            db.session.add(PokemonType(type_=name))
    db.session.flush()


def seed_bulbasaur():
    #Creates Bulbasaur from pta3 data

    #Find the PTA3 Ruleset
    ruleset = Ruleset.query.filter_by(key="pta3").first()

    if ruleset is None:
        raise ValueError("PTA3 Ruleset does not exist")

    seed_pokemon_types()

    #Find or create the Bulbasuar evolutionary family
    family = PokemonFamily.query.filter_by(ruleset_id=ruleset.id, name="Bulbasaur", slug="bulbasaur").first()
    if family is None:
        family = PokemonFamily(ruleset_id=ruleset.id, name="Bulbasaur", slug="bulbasaur")
        db.session.add(family)
        db.session.flush()

    #Find or create the Stable Content Entry
    entry = ContentEntry.query.filter_by(ruleset_id=ruleset.id, content_type="pokemon_species", slug="bulbasaur").first()
    if entry is None:
        entry = ContentEntry(name="Bulbasaur", ruleset_id=ruleset.id, content_type="pokemon_species", slug="bulbasaur")
        db.session.add(entry)
        db.session.flush()

    existing_species = (
        PokemonSpecies.query
        .join(ContentVersion)
        .filter(ContentVersion.content_entry_id == entry.id)
        .first()
    )

    if existing_species is not None:
        db.session.commit()
        print("That guy already exists!")
        return existing_species

    latest_version = (
        ContentVersion.query
        .filter_by(content_entry_id = entry.id)
        .order_by(ContentVersion.version_number.desc())
        .first()
    )

    version_number = (
        latest_version.version_number + 1
        if latest_version else 1
    )

    version = ContentVersion(
        content_entry_id = entry.id,
        version_number = version_number,
        change_summary = "Initial PTA3 Pokedex entry"
    )
    db.session.add(version)
    db.session.flush()

    bulbasaur = PokemonSpecies(
        content_version_id=version.id,
        family_id=family.id,
        form_type="base",
        stage=1,
        hp=30,
        attack=5,
        defense=5,
        special_attack=7,
        special_defense=7,
        speed=5,
        size="Small",
        weight="Light",
        egg_hatch_rate="10 Days",
        diet="Phototroph",
        national_dex_number = 1
    )

    db.session.add(bulbasaur)
    db.session.flush()


    # Assign Bulbasaur's types.
    grass = PokemonType.query.filter_by(type_="Grass").one()
    poison = PokemonType.query.filter_by(type_="Poison").one()

    db.session.add(
        PokemonSpeciesType(
            species_id=bulbasaur.id,
            type_1=grass.id,
            type_2=poison.id
        )
    )

    db.session.commit()

    print("Bulbasaur created successfully.")

    return bulbasaur
