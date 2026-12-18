from app.extensions import db

class PokemonType(db.Model):
    __tablename__ = "pokemon_types"
    
    id = db.Column(db.Integer, primary_key=True)
    type_ = db.Column(db.String(30), nullable=False, unique=True)

