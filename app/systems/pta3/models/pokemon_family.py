from app.extensions import db

class PokemonFamily(db.Model):
    __tablename__ = "pokemon_families"
    
    __table_args__ = (
        db.CheckConstraint("length(trim(name)) > 0", name="check_pokemon_family_name_not_empty"),
        db.CheckConstraint("length(trim(slug)) > 0", name="check_pokemon_family_slug_not_empty"),
        db.CheckConstraint(
                    "rarity IN ('common', 'uncommon', 'rare')",
                    name="check_pokemon_family_rarity"
                ),
        db.UniqueConstraint(
            "ruleset_id",
            "slug",
            name="uq_pokemon_family_ruleset_slug"
        ),
    )


    id = db.Column(db.Integer, primary_key=True)

    ruleset_id = db.Column(db.Integer, db.ForeignKey("rulesets.id"), nullable=False)


    #Family identification
    name = db.Column(db.String(150), nullable=False)
    slug = db.Column(db.String(180), nullable=False)

    rarity = db.Column(db.String(50), nullable=True)

    #Relationships
    ruleset = db.relationship("Ruleset")
    species = db.relationship("PokemonSpecies", back_populates="family")