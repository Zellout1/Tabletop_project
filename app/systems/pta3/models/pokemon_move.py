from app.extensions import db

class PokemonMove(db.Model):
    __tablename__ = "pokemon_moves"
    
    __table_args__ = (
        db.CheckConstraint("attack_type IN ('attack', 'special_attack', 'effect', 'field_effect', 'attack_or_special_attack')", name="check_valid_pokemon_attack_type"),
        db.CheckConstraint("frequency IN ('at_will', '3/day', '1/day', '1/GMAX')", name="check_valid_pokemon_move_frequency"),
        db.CheckConstraint("damage_die_size IS NULL OR damage_die_size > 0 ", name="check_valid_pokemon_move_die_size"),
        db.CheckConstraint("damage_die_count IS NULL OR damage_die_count > 0 ", name="check_valid_pokemon_move_die_count"),
        db.CheckConstraint("(damage_die_count IS NULL AND damage_die_size IS NULL) OR (damage_die_count IS NOT NULL AND damage_die_size IS NOT NULL)", name="check_pokemon_move_die_together")
    )


    id = db.Column(db.Integer, primary_key=True)

    #Move Identification
    content_version_id = db.Column(db.Integer, db.ForeignKey("content_versions.id"), nullable=False, unique=True)
    type_id = db.Column(db.Integer, db.ForeignKey("pokemon_types.id"), nullable=True)
    

    #Move Mechanics
    attack_type = db.Column(db.String(50), nullable=False)
    frequency = db.Column(db.String(50), nullable=False)

    range_type = db.Column(db.String(50), nullable=False)
    range_ft = db.Column(db.Integer, nullable=True)

    aoe_type = db.Column(db.String(50), nullable=True)
    aoe_size_ft = db.Column(db.Integer, nullable=True)

    damage_die_size = db.Column(db.Integer, nullable=True)
    damage_die_count = db.Column(db.Integer, nullable=True)

    description = db.Column(db.Text, nullable=True)
    
    #Relationships
    content_version = db.relationship("ContentVersion")
    pokemon_type = db.relationship("PokemonType")

    species_association = db.relationship("PokemonSpeciesMove", back_populates="pokemon_move")

