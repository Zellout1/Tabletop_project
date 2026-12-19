from app.extensions import db

class PokemonEvolution(db.Model):
    __tablename__ = "pokemon_evolutions"
    
    __table_args__ = (
        db.CheckConstraint("from_species_id != to_species_id", name="check_pokemon_evolution_different_species"),
    )


    id = db.Column(db.Integer, primary_key=True)

    from_species_id = db.Column(db.Integer, db.ForeignKey("pokemon_species.id"), nullable=False, index=True)
    to_species_id = db.Column(db.Integer, db.ForeignKey("pokemon_species.id"), nullable=False, index=True)

    evolution_method = db.Column(db.String(100), nullable=True)
    condition_description = db.Column(db.Text, nullable=True)


    #Relationships
    from_species = db.relationship("PokemonSpecies", foreign_keys=[from_species_id], back_populates="evolutions")
    to_species = db.relationship("PokemonSpecies", foreign_keys=[to_species_id], back_populates="evolved_from")