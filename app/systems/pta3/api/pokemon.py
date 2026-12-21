from flask import jsonify, request
from flask_login import current_user
from sqlalchemy import and_, func, or_
from sqlalchemy.orm import joinedload

from app.extensions import db
from app.api.v1 import api_v1
from app.models import ContentEntry, ContentVersion
from app.systems.pta3.models import PokemonSpecies, PokemonSpeciesType


@api_v1.route("/pta3/pokemon/<slug>", methods=["GET"])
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

    if version is None:
        return jsonify({"error": "Pokemon version entry not found"}), 404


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


    return jsonify({
        "id": entry.id,
        "national_dex": species.national_dex_number,
        "name": entry.name,
        "slug": entry.slug,
        "version": version.version_number,
        "family": species.family.name,
        "form_type": species.form_type,
        "stage": species.stage,

        "types": _serialize_types(species),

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

def _serialize_types(species):
     pokemon_types = species.types

     if pokemon_types is None:
          return{"primary":None, "secondary":None}

     return{
          "primary":pokemon_types.primary_type.type_,
          "secondary":(pokemon_types.secondary_type.type_
          if pokemon_types.secondary_type else None)
     }


@api_v1.route("/pta3/pokemon", methods=["GET"])
def get_pokemon_catalogue():
    if not current_user.is_authenticated:
        return jsonify({"error":"Authentication required"}), 401

    #Read and validate the query parameters
    search = request.args.get("q", "").strip()
    page = max(request.args.get("page", 1, type=int) or 1, 1)
    per_page = request.args.get("per_page", 24, type=int) or 24
    per_page = min(max(per_page, 1), 100)


    #Find the latest version number for every content entry
    latest_versions =(
        db.session.query(
            ContentVersion.content_entry_id.label("entry_id"),
            func.max(ContentVersion.version_number).label("latest_version")
        )
        .group_by(ContentVersion.content_entry_id)
        .subquery()
    )

    #Build the catalogue entry
    query = (
        db.session.query(ContentEntry, PokemonSpecies)
        .join(ContentVersion, ContentVersion.content_entry_id == ContentEntry.id)
        .join(latest_versions, and_(
                latest_versions.c.entry_id == ContentVersion.content_entry_id,
                latest_versions.c.latest_version == ContentVersion.version_number
        ))
        .join(PokemonSpecies, PokemonSpecies.content_version_id == ContentVersion.id)
        .filter(ContentEntry.content_type == "pokemon_species")
        .filter(ContentEntry.ruleset.has(key="pta3"))
        .filter(ContentEntry.archived_at.is_(None))
        .options(
            joinedload(PokemonSpecies.family),
            joinedload(PokemonSpecies.types).joinedload(PokemonSpeciesType.primary_type),
            joinedload(PokemonSpecies.types).joinedload(PokemonSpeciesType.secondary_type)
        )
        .order_by(ContentEntry.name.asc())
    )

    #Apply search when search term is provided
    if search:
         query = query.filter(
              or_(
                   ContentEntry.name.ilike(f"%{search}%"),
                   ContentEntry.slug.ilike(f"%{search}%")
              )
         )

    #Execute query with pagination
    results = query.paginate(
         page=page,
         per_page=per_page,
         error_out=False
    )

    #Convert the database objects into JSON-friendly dictionaries
    pokemon_list = []

    for entry, species in results.items:
        pokemon_list.append({
            "id": entry.id,
            "national_dex": species.national_dex_number,
            "name": entry.name,
            "slug": entry.slug,
            "family": species.family.name if species.family else None,
            "form_type": species.form_type,
            "stage": species.stage,
            "types": _serialize_types(species)
        })

    return jsonify({
        "pokemon": pokemon_list,
        "pagination":{
             "page": results.page,
             "per_page": results.per_page,
             "total": results.total,
             "pages": results.pages,
             "has_next": results.has_next,
             "has_prev": results.has_prev

        }
    })
