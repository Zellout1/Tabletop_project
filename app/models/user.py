from flask_login import UserMixin

from app.extensions import db

class User(db.Model, UserMixin):
    __tablename__ = "users"

    __table_args__ = (
        db.CheckConstraint("role IN ('user', 'superuser')", name="check_valid_user_role"),
        db.CheckConstraint("length(trim(username)) > 0", name="check_valid_username"),
        db.CheckConstraint("length(trim(email)) > 0", name="check_valid_email"),
    )

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")


    #Relationships
    campaign_memberships = db.relationship("CampaignMembership", back_populates="user")
    created_characters = db.relationship("Character", foreign_keys="Character.created_by_id", back_populates="creator")
    owned_characters = db.relationship("Character", foreign_keys="Character.owner_id", back_populates="owner")

    owned_content_sources = db.relationship("ContentSource", foreign_keys="ContentSource.owner_id", back_populates="owner")
    created_content_sources = db.relationship("ContentSource", foreign_keys="ContentSource.created_by_id",  back_populates="creator")

    owned_content_entries = db.relationship("ContentEntry", foreign_keys="ContentEntry.owner_id", back_populates="owner")
    created_content_entries = db.relationship("ContentEntry", foreign_keys="ContentEntry.created_by_id",  back_populates="creator")

    created_content_versions = db.relationship("ContentVersion", back_populates="creator")
    
