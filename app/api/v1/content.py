from flask import jsonify
from flask_login import current_user

from sqlalchemy import or_
from sqlalchemy.orm import joinedload

from app.api.v1 import api_v1
from app.models import ContentEntry

@api_v1.route("/content", methods=["GET"])
def list_content():
    if not current_user.is_authenticated:
        return jsonify({"error": "Authentication required"}), 401

    entries = (
        ContentEntry.query
        .options(joinedload(ContentEntry.ruleset))
        .filter(
            or_(
                ContentEntry.owner_id == current_user.id,
                ContentEntry.owner_id.is_(None)
            )
        )
        .filter(ContentEntry.archived_at.is_(None))
        .order_by(ContentEntry.name.asc())
        .all()
    )

    items = []

    for entry in entries:
        items.append({
            "id": entry.id,
            "name": entry.name,
            "slug": entry.slug,
            "description": entry.description,
            "content_type": entry.content_type,
            "ruleset": {
                "id": entry.ruleset.id,
                "key": entry.ruleset.key,
                "name": entry.ruleset.name
            }
        })

    return jsonify({"items":items, "count": len(items)})