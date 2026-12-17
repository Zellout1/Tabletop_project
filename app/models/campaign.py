from app.extensions import db
from datetime import datetime, timezone

class Campaign(db.Model):
    __tablename__ = "campaigns"

    __table_args__ = (
        db.CheckConstraint("length(trim(name)) > 0", name="check_campaign_name_not_empty"), 
    )

    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    ruleset_id = db.Column(db.Integer, db.ForeignKey("rulesets.id"), nullable=False)
    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    ruleset = db.relationship("Ruleset", back_populates="campaigns")
    memberships = db.relationship("CampaignMembership", back_populates="campaign")
    creator = db.relationship("User", foreign_keys=[created_by_id])
    characters = db.relationship("Character", back_populates="campaign")


    
    