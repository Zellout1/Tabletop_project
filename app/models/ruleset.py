from app.extensions import db


class Ruleset(db.Model):
    __tablename__ = "rulesets"

    __table_args__ = (
        db.CheckConstraint("length(trim(name)) > 0", name="check_ruleset_name_not_empty"),
        db.CheckConstraint("length(trim(key)) > 0", name="check_ruleset_key_not_empty"), 
    )
    
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.String(500))
    is_available = db.Column(db.Boolean, default=False, nullable=False)

    campaigns = db.relationship("Campaign", back_populates="ruleset")
    characters = db.relationship("Character", back_populates="ruleset")
    content_entries = db.relationship("ContentEntry", back_populates="ruleset")