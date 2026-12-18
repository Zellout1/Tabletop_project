from app.extensions import db

class PokemonSpecies(db.Model):
    __tablename__ = "pokemon_species"
    
    __table_args__ = (
        db.CheckConstraint(
            "hp > 0 AND attack >= 0 AND defense >= 0 "
            "AND special_attack >= 0 AND special_defense >= 0 "
            "AND speed >= 0",
            name="check_pokemon_species_stats_valid"
        ),
        db.CheckConstraint(
            "form_type IN ('base', 'mega', 'gigantamax', 'other')",
            name="check_pokemon_species_form_type"
        ),
        db.CheckConstraint(
            "stage > 0",
            name="check_pokemon_species_stage_positive"
        ),
    )


    id = db.Column(db.Integer, primary_key=True)

    content_version_id = db.Column(db.Integer, db.ForeignKey("content_versions.id"), nullable=False, unique=True)

    #Identity
    family_id = db.Column(db.Integer, db.ForeignKey("pokemon_families.id"), nullable=False)
    base_species_id = db.Column(db.Integer, db.ForeignKey("pokemon_species.id"), nullable=True)
    form_type = db.Column(db.String(20), nullable=False, default="base")

    stage = db.Column(db.Integer, nullable=False)

    #Stats
    hp = db.Column(db.Integer, nullable=False)
    attack = db.Column(db.Integer, nullable=False)
    defense = db.Column(db.Integer, nullable=False)
    special_attack = db.Column(db.Integer, nullable=False)
    special_defense = db.Column(db.Integer, nullable=False)
    speed = db.Column(db.Integer, nullable=False)

    
    size = db.Column(db.String(50), nullable=True)
    weight = db.Column(db.String(50), nullable=True)

    egg_hatch_rate = db.Column(db.String(50), nullable=True)
    diet = db.Column(db.String(50), nullable=True)
    rarity = db.Column(db.String(50), nullable=True)


    #Relationships
    family = db.relationship("PokemonFamily", back_populates="species")
    base_species = db.relationship("PokemonSpecies", remote_side=[id], backref=db.backref("alternate_forms"))
    types =  db.relationship("PokemonSpeciesType", back_populates="species", uselist=False, cascade="all, delete-orphan")
    