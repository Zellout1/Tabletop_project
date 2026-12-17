# Project Status

Last updated: 2026-12-17

## Project overview

A web-based tabletop RPG platform inspired by D&D Beyond.

The goal is to support multiple tabletop systems through independent ruleset modules, while sharing common platform functionality such as accounts, campaigns, characters, content libraries and inventory management.

Initial target rulesets:
- Pokémon Tabletop Adventures 3 (PTA3)
- Pathfinder 2e (PF2e)
- D&D 5.5e

## Development environment

- Operating system: Windows
- IDE: Visual Studio Code
- Language: Python
- Framework: Flask
- Database: PostgreSQL 18
- ORM: SQLAlchemy / Flask-SQLAlchemy
- Database migrations: Flask-Migrate / Alembic
- Database driver: psycopg
- Templates: Jinja
- Frontend: HTML, CSS and vanilla JavaScript initially
- Testing: pytest

The application is intended to be deployed to an Ubuntu server eventually.

## Implemented functionality

### Application foundation
- Flask application factory (`create_app`).
- Application configuration through environment variables.
- PostgreSQL connection.
- Flask-SQLAlchemy integration.
- Flask-Migrate integration.
- Flask-Login integration.
- CSRF protection using Flask-WTF.
- Authentication with Argon2id password hashing.
- Base layout and dashboard route.
- Registration and login functionality.

### Database models

The following models have been implemented:

- `User`
- `Ruleset`
- `Campaign`
- `CampaignMembership`
- `Character`
- `ContentSource`
- `ContentEntry`

### Content infrastructure

`ContentSource` currently stores information about content origins, including:
- Source name and type.
- Publisher and publication information.
- Edition.
- Licensing information and reference URLs.
- Distribution status.
- Ownership and creator.

`ContentEntry` currently stores shared metadata for individual content entries:
- Name and slug.
- Description.
- Associated ruleset.
- Content type.
- Owner and creator.
- Creation and update timestamps.
- Archive timestamp.

Actual ruleset-specific content data and content versioning have not yet been implemented.

### Database migrations

The Alembic migration history has been recovered and currently reaches:

`820b1150deaa` — Add content entries.

The development database was successfully rebuilt using the migration history.

### Tests

- pytest is configured.
- Development and test databases are separated.
- The test fixture verifies that it is connected to `tabletop_test` before creating or dropping tables.
- Current result: 9 passing tests.

## Current development state

The dashboard is mostly an empty placeholder.

The content infrastructure exists at database