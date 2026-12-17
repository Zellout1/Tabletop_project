# Development Log

This document records significant implementation changes, architectural decisions, bugs and fixes.

---

## 2026-12-14 — Project foundation

### Database and application setup
- Established Flask application architecture.
- Configured PostgreSQL as the primary database.
- Set up SQLAlchemy and Flask-Migrate.
- Created development and test databases.
- Established the initial database models.

### Authentication
- Implemented user registration and login.
- Integrated Flask-Login.
- Implemented Argon2id password hashing.
- Added CSRF protection.

---

## 2026-12-15 — Core architecture

### Campaigns and characters
- Developed the initial campaign and character database models.
- Established campaign membership and role relationships.
- Discussed the distinction between character ownership and campaign membership.

### Rulesets
- Established the modular monolith architecture.
- Agreed that individual rulesets control their own character creation workflows.
- Established the shared ruleset interface concept.

### Content architecture
- Discussed the separation between content definitions and character instances.
- Established shared content metadata alongside ruleset-specific content tables.
- Agreed on reusable homebrew content and sharing without ownership transfer.

---

## 2026-12-16 — Content infrastructure

### Content sources
- Implemented the `ContentSource` model.
- Added source types and distribution status validation.
- Added ownership and creator relationships.
- Created tests for ContentSource.
- Confirmed tests passed.

### Content entries
- Designed the `ContentEntry` model.
- Implemented content identity and metadata.
- Added ruleset, owner and creator relationships.
- Added slug uniqueness scoped to ruleset and content type.

### Database architecture
- Agreed on content collections, versioning, dependencies, sharing and provenance.
- Established PostgreSQL as the authoritative data store.
- Confirmed Google Sheets would be optional import/export functionality.

---

## 2026-12-17 — Database recovery and test safety

### Migration issue
- Discovered that the development database's application tables had been dropped by an incorrectly configured test fixture.
- Identified that the test fixture had changed the application configuration after SQLAlchemy initialization.
- Confirmed that the Alembic migration history remained intact.

### Recovery
- Corrected the ContentEntry migration after identifying that it attempted to recreate existing tables.
- Used Alembic to rebuild the development database from the migration history.
- Successfully restored the application schema through migration `820b1150deaa`.

### Test safety
- Updated the application factory to accept test configuration before database initialization.
- Added a database-name assertion to the test fixture.
- Ensured the assertion runs inside the Flask application context.
- Confirmed all 9 tests pass.

### Documentation
- Created project documentation:
  - `PROJECT_STATUS.md`
  - `ARCHITECTURE.md`
  - `DEVELOPMENT_LOG.md`

---

## Current next task

Begin implementing the content library interface, starting with the existing dashboard and base layout.

Prioritise visible website functionality while keeping the existing architecture intact.
