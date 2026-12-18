from app.extensions import db
from datetime import datetime, timezone


class ContentEntry(db.Model):
    __tablename__ = "content_entries"

    __table_args__ = (
        db.CheckConstraint("length(trim(name)) > 0", name="check_content_entry_name_not_empty"),
        db.CheckConstraint("length(trim(slug)) > 0", name="check_content_entry_slug_not_empty"),
        db.UniqueConstraint(
            "ruleset_id",
            "content_type",
            "slug",
            name="uq_content_entry_ruleset_type_slug"
        ),
    )


    id = db.Column(db.Integer, primary_key=True)

    # Content identification
    name = db.Column(db.String(150), nullable=False)
    slug = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text)

    # Ruleset and content type
    ruleset_id = db.Column(
        db.Integer,
        db.ForeignKey("rulesets.id"),
        nullable=False
    )
    content_type = db.Column(db.String(50), nullable=False)

    # Ownership and creation
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    # Timestamps
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    updated_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    archived_at = db.Column(db.DateTime(timezone=True), nullable=True)


    #Relationships
    owner = db.relationship("User", foreign_keys=[owner_id], back_populates="owned_content_entries")
    creator = db.relationship("User", foreign_keys=[created_by_id], back_populates="created_content_entries")
    ruleset = db.relationship("Ruleset", back_populates="content_entries")

    versions = db.relationship("ContentVersion", back_populates="entry", order_by="ContentVersion.version_number", cascade="all, delete-orphan")
    

