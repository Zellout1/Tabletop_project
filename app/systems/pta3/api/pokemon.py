from flask import jsonify
from flask_login import current_user
from sqlalchemy.orm import joinedload

from app.api.v1 import api_v1
from app.models import ContentEntry, ContentVersion
from app.systems.pta3.models import PokemonSpecies, PokemonSpeciesType


@api_v1.route("/pokemon/<slug>", methods=["GET"])
def get_pokemon(slug):
    if not current_user.is_authenticated:
        return jsonify({"error":"Authentication required"}), 401


    #Find pokemon's entry
    entry = (
        ContentEntry.query
        .options(joinedload(ContentEntry.ruleset))
        .filter_by(
            slug=slug,
            content_type="pokemon_species"
        )
        .filter(ContentEntry.ruleset.has(key="pta3"))
        .filter(ContentEntry.archived_at.is_(None))
        .first()
    )

    if entry is None:
        return jsonify({"error": "Pokemon data entry not found"}), 404

    #Retrieve newest version
    version = (
        ContentVersion.query
        .filter_by(content_entry_id=entry.id)
        .order_by(ContentVersion.version_number.desc())
        .first()
    )

    #Retrieve species
    species = (
        PokemonSpecies.query
        .options(
            joinedload(PokemonSpecies.family),
            joinedload(PokemonSpecies.types).joinedload(PokemonSpeciesType.primary_type),
            joinedload(PokemonSpecies.types).joinedload(PokemonSpeciesType.secondary_type)
        )
        .filter_by(content_version_id=version.id)
        .first()
    )

    if species is None:
            return jsonify({"error": "Pokemon data not found"}), 404

    pokemon_types = species.types

    return jsonify({
        "id": entry.id,
        "national_dex": species.national_dex_number,
        "name": entry.name,
        "slug": entry.slug,
        "version": version.version_number,
        "family": species.family.name,
        "form_type": species.form_type,
        "stage": species.stage,

        "types":{
             "primary":pokemon_types.primary_type.type_,
             "secondary": (pokemon_types.secondary_type.type_
                           if pokemon_types.secondary_type else None)
        },

        "stats":{
            "hp": species.hp,
            "attack": species.attack,
            "defense": species.defense,
            "special_attack": species.special_attack,
            "special_defense": species.special_defense,
            "speed": species.speed
        },

        "biology":{
             "size": species.size,
            "weight": species.weight,
    
            "egg_hatch_rate": species.egg_hatch_rate,
            "diet": species.diet,
            "rarity": species.family.rarity
        }
    })

