from app.extensions import db
from datetime import datetime, timezone


class ContentSource(db.Model):
    __tablename__ = "content_sources"

    __table_args__ = (
        db.CheckConstraint("length(trim(name)) > 0", name="check_content_source_name_not_empty"),
        db.CheckConstraint("source_type IN ('official_srd', 'licensed_publication', 'homebrew', 'internal', 'other')", name="check_valid_content_source_type"),
        db.CheckConstraint("distribution_status IN ('approved', 'restricted', 'unknown', 'not_applicable')", name="check_valid_distribution_status"),
    )

    
    id = db.Column(db.Integer, primary_key=True)
    
    #Source identification
    name = db.Column(db.String(150), nullable=False)
    source_type = db.Column(db.String(30), nullable=False)


    #Publishing information
    publisher = db.Column(db.String(150))
    publication = db.Column(db.String(200))
    edition = db.Column(db.String(50))


    #Licensing information
    license_name = db.Column(db.String(150))
    license_url = db.Column(db.String(500))
    reference_url = db.Column(db.String(500))
    attribution_text = db.Column(db.Text)

    distribution_status = db.Column(db.String(30), nullable=False, default="unknown")


    #Ownership and creation
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    

    #Relationships
    owner = db.relationship("User", foreign_keys=[owner_id], back_populates="owned_content_sources")
    creator = db.relationship("User", foreign_keys=[created_by_id], back_populates="created_content_sources")

    