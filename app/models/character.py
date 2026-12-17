from app.extensions import db
from datetime import datetime, timezone
from sqlalchemy.dialects.postgresql import JSONB

class Character(db.Model):
    __tablename__ = "characters"

    __table_args__ = (
        db.CheckConstraint("length(trim(name)) > 0", name="check_character_name_not_empty"), 
    )

    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    campaign_id = db.Column(db.Integer, db.ForeignKey("campaigns.id"), nullable=True)
    ruleset_id = db.Column(db.Integer, db.ForeignKey("rulesets.id"), nullable=False)

    data = db.Column(JSONB, nullable=False, default=dict)

    
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)



    campaign = db.relationship("Campaign", back_populates="characters")
    ruleset = db.relationship("Ruleset", back_populates="characters")

    creator = db.relationship("User", foreign_keys=[created_by_id], back_populates="created_characters")
    owner = db.relationship("User", foreign_keys=[owner_id], back_populates="owned_characters")
