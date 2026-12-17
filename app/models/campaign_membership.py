from app.extensions import db
from datetime import datetime, timezone

class CampaignMembership(db.Model):
    __tablename__ = "campaign_memberships"

    __table_args__ = (
            db.UniqueConstraint("user_id", "campaign_id"), 
            db.CheckConstraint("role IN ('player', 'dm')", name="check_valid_campaign_role"),
    )
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    campaign_id = db.Column(db.Integer, db.ForeignKey("campaigns.id"), nullable=False)
    role = db.Column(db.String(20), default="player", nullable=False)
    joined_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    

    campaign = db.relationship("Campaign", back_populates="memberships")
    user = db.relationship("User", back_populates="campaign_memberships")