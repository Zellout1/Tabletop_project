from app.models import ContentEntry, ContentVersion



def create_content_version(session, entry, version_number=1, user=None, change_summary=None):
    version = ContentVersion(
        entry = entry,
        version_number=version_number,
        created_by=user.id if user else None,
    )

    session.add(version)
    session.flush()
        
    return version


def create_content(session, ruleset, name, owner_id=None, archived_at=None):
    #Create a content enntry for testing
    entry = ContentEntry(
        name = name,
        slug = name.lower().replace(" ","-"),
        content_type = "test",
        ruleset_id = ruleset.id,
        owner_id = owner_id,
        archived_at = archived_at
    )

    session.add(entry)
    session.commit()

    return entry
