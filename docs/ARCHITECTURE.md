# Architecture and Design Decisions

Last updated: 2026-12-17

## 1. Overall architecture

The application uses a **modular monolith** architecture.

It is one Flask application with a shared platform core and independent ruleset modules.

It is not designed as a collection of microservices or separate websites.

### Shared platform core

The platform core manages functionality common to all rulesets:

- User accounts and authentication.
- Permissions and access control.
- Characters and ownership.
- Campaigns and memberships.
- Content libraries and sharing.
- Inventory infrastructure.
- Data persistence.
- Common UI components.
- Import and export functionality.

### Ruleset modules

Each ruleset module implements its own game-specific functionality.

Initial rulesets:

- Pokémon Tabletop Adventures 3.
- Pathfinder 2e.
- D&D 5.5e.

Ruleset modules should control their own character creation workflows, validation, mechanics and character sheet rendering.

The shared platform should not contain large numbers of conditional statements for individual rulesets.

## 2. Ruleset module interface

Each ruleset should implement a common interface.

### Required capabilities

- Ruleset metadata.
- Character creation.
- Character validation.
- Character sheet rendering.

### Optional capabilities

- Random character generation.
- Stat calculations.
- Specialised inventory management.
- Other ruleset-specific functionality.

Optional capabilities should be explicitly declared as supported or unsupported, with sensible defaults.

Each ruleset may register additional database models and tables when required.

For example, PTA3 may need specialised tables for individual Pokémon, while Pathfinder may need different specialised models.

The platform core should not force every ruleset into the same character creation workflow.

Shared UI components may be reused where sensible.

## 3. Database design

### Technology

- PostgreSQL.
- SQLAlchemy / Flask-SQLAlchemy.
- Alembic through Flask-Migrate.

### Relational data vs JSONB

Use relational tables for data that needs to be searched, filtered, connected, referenced or constrained frequently.

Use PostgreSQL JSONB for flexible ruleset-specific properties where structures differ significantly between systems.

Do not put the entire content library or all character data into one generic JSONB structure.

### Shared vs ruleset-specific data

The shared platform owns common entities such as:

- Users.
- Campaigns.
- Campaign memberships.
- Characters.
- Content metadata.
- Ownership and access relationships.

Ruleset modules own their game-specific data structures.

## 4. Character and campaign architecture

### Character ownership

Character ownership is separate from campaign membership.

Characters can exist independently of campaigns.

A character may be:
- Owned by a player.
- Created by a DM.
- Shared with a campaign.
- Transferred or claimed by another user.

A DM should be able to create characters and later allow players to claim or receive them.

### Campaigns

Initially, each campaign has one ruleset.

Campaign membership determines participation and campaign permissions, not automatic ownership of every character associated with the campaign.

## 5. Content architecture

### Content definitions vs instances

A content definition describes something available in a ruleset.

An instance represents an actual object or selection belonging to a character.

Examples:

| Definition | Instance |
|---|---|
| Pokémon species | Individual Pokémon |
| Item definition | Inventory item |
| Spell definition | Character's known/prepared spell |
| Ancestry | Character's selected ancestry |
| Feat | Character's selected feat |

These should be represented separately.

### Content infrastructure

The shared platform provides:
- `ContentEntry`: stable identity and metadata.
- `ContentVersion`: individual revisions of an entry.
- `ContentSource`: information about the origin of content.
- Content ownership.
- Visibility and permissions.
- Sharing and copying.
- Collections.
- Dependencies.
- Provenance.

Ruleset-specific tables store the actual game data and reference a particular content version.

### Content sources

Sources represent where content originated.

Planned source types:

- `official_srd`
- `licensed_publication`
- `homebrew`
- `internal`
- `other`

Distribution status values:

- `approved`
- `restricted`
- `unknown`
- `not_applicable`

A source may include:
- Publisher.
- Publication.
- Edition.
- License name and URL.
- Reference URL.
- Attribution text.

A content entry can reference multiple sources through an association table.

This is useful when the same game option appears in multiple publications.

### Collections

Collections are reusable groupings of content.

They should support:
- Named collections.
- Nested collections through a parent relationship.
- Multiple rulesets in one collection.
- Multiple entries in one collection.
- One entry appearing in multiple collections.
- Inclusion of other collections without changing their ownership or parent structure.

Entries remain associated with their own rulesets, even when placed in a mixed-ruleset collection.

Users should be able to filter collections by ruleset.

Collection parentage and collection inclusion are separate concepts.

### Sharing and permissions

Sharing should not transfer ownership.

The owner retains control over the original content.

Planned permissions:

- View.
- Use.
- Copy.
- Edit.
- Manage sharing.

View automatically includes Use and Copy.

Edit and Manage Sharing are additional permissions.

Public visibility allows users to discover, view, use and copy content, but does not grant editing or management rights.

Collection permissions and individual entry permissions are separate.

Public collections must not automatically expose private entries inside them.

### References, copies and forks

Three different relationships are supported conceptually:

**Reference**
- Uses the original content.
- Can follow future updates.
- Does not create an independent copy.

**Copy**
- Creates an independent duplicate.
- Changes do not affect the original.

**Fork**
- Creates an independent duplicate.
- Retains provenance pointing to the original entry and version.

A `content_derivations` table will record copy and fork history.

### Versioning

`ContentEntry` represents a stable identity.

`ContentVersion` represents a particular revision.

Editing content creates a new version rather than overwriting the old one.

Ruleset-specific data tables reference `content_version_id`.

Campaigns follow the latest version by default.

A DM may pin an entry to a specific version. Unpinning returns it to following the latest version.

DMs should receive notifications when followed content changes.

Pinned entries should not trigger notifications for versions they are not following.

### Dependencies

Content entries can depend on other entries.

Planned dependency types:

- `required`
- `optional`
- `prerequisite`
- `related`

Dependencies belong to a specific content version.

A dependency may optionally specify an exact required version. Otherwise, it follows the latest version.

When copying content, the platform should identify missing dependencies and allow the user to:
- Copy the dependencies.
- Reference accessible originals.
- Copy incomplete content with a warning.

Dependencies may cross collections and sources.

### Overrides and variants

Homebrew content must not modify official/system content directly.

An override is a separate homebrew entry that can take precedence over another entry in a particular context.

A variant is an independent entry that retains provenance to its source.

For example, a regional Water-type Pikachu should coexist with the official Electric-type Pikachu.

Override precedence will be implemented separately from the basic content identity and versioning infrastructure.

## 6. Items and inventory

Item definitions and character inventory instances are separate.

The platform should support:
- System/default item definitions.
- User-created item definitions.
- Campaign-specific item definitions.
- Individual inventory instances.

Items should be reusable across campaigns and characters where permissions allow.

## 7. Random character generation

Random generation should be implemented by individual ruleset modules.

The platform should support three general approaches:

1. Fully random character generation.
2. Random generation with user-defined constraints.
3. Random generation of selected sections only.

Rulesets determine the actual generation rules.

## 8. Google integration

Google OAuth login is an optional authentication feature.

Google Sheets integration is optional and primarily intended for:
- Importing data.
- Exporting data.
- Portability.

Google Sheets is not the authoritative database.

PostgreSQL and the website remain the source of truth.

## 9. Frontend architecture

Initial frontend:

- Jinja templates.
- HTML.
- CSS.
- Vanilla JavaScript.

The frontend should be responsive and support mobile devices.

A larger frontend framework such as Vue or React may be considered later if the application complexity justifies it.

The backend should expose API functionality where appropriate.

## 10. Development principles

- Build incrementally.
- Keep shared platform logic separate from ruleset-specific mechanics.
- Avoid unnecessary abstraction.
- Preserve historical content versions.
- Keep ownership distinct from access.
- Make homebrew reusable and shareable.
- Prefer relational data where relationships matter.
- Use JSONB where flexibility is genuinely useful.
- Avoid building infrastructure before there is a concrete need for it.
- Prioritise usable website functionality alongside backend development.
