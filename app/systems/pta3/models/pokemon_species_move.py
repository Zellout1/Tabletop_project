from app.extensions import db

class PokemonSpeciesMove(db.Model):
    __tablename__ = "pokemon_species_moves"

    __table_args__ = (
        db.UniqueConstraint("species_id", "pokemon_move_id", "move_category", name="uq_pokemon_species_move_category"),
        db.CheckConstraint("move_category IN ('standard', 'signature', 'gigantamax', 'legendary')", name="check_valid_pokemon_move_category"),
        db.CheckConstraint("display_order > 0", name="check_valid_display_order")
    )
    
    id = db.Column(db.Integer, primary_key=True)

    species_id = db.Column(db.Integer, db.ForeignKey("pokemon_species.id"), nullable=False)

    pokemon_move_id = db.Column(db.Integer, db.ForeignKey("pokemon_moves.id"), nullable=False, index=True)

    move_category = db.Column(db.String(50), nullable=False)
    display_order= db.Column(db.Integer, nullable=False, default=1)



    #Relationships
    species =  db.relationship("PokemonSpecies", back_populates="species_moves")
    pokemon_move = db.relationship("PokemonMove", back_populates="species_association")

