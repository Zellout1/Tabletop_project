from app.extensions import db

class PokemonSpeciesType(db.Model):
    __tablename__ = "pokemon_species_types"

    __table_args__ = (
        db.UniqueConstraint("species_id", name="uq_pokemon_species_type"),
        db.CheckConstraint("type_2 IS NULL OR type_1 != type_2", name="check_valid_species_type_different")
    )
    
    id = db.Column(db.Integer, primary_key=True)

    species_id = db.Column(db.Integer, db.ForeignKey("pokemon_species.id"), nullable=False, unique=True)

    type_1 = db.Column(db.Integer, db.ForeignKey("pokemon_types.id"), nullable=False)
    type_2 = db.Column(db.Integer, db.ForeignKey("pokemon_types.id"), nullable=True)

    #Relationships
    species =  db.relationship("PokemonSpecies", back_populates="types")
    primary_type = db.relationship("PokemonType", foreign_keys=["type_1"])
    secondary_type = db.relationship("PokemonType", foreign_keys=["type_2"])
