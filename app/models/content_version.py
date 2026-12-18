from app.extensions import db
from datetime import datetime, timezone


class ContentVersion(db.Model):
    __tablename__ = "content_versions"

    __table_args__ = (
        db.CheckConstraint("version_number > 0", name="check_content_version_number_positive"),
        db.UniqueConstraint(
            "content_entry_id",
            "version_number",
            name="uq_content_version_entry_number"
        ),
    )


    id = db.Column(db.Integer, primary_key=True)

    content_entry_id = db.Column(db.ForeignKey("content_entries.id"), nullable=False)

    version_number = db.Column(db.Integer, nullable=False)
    change_summary = db.Column(db.Text, nullable=True)
    created_by = db.Column(db.ForeignKey("users.id"), nullable=True)

    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    #Relationships
    entry = db.relationship("ContentEntry", back_populates="versions")
    creator = db.relationship("User", back_populates="created_content_versions")
