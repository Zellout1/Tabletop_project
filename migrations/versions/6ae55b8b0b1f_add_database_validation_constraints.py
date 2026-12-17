"""Add database validation constraints

Revision ID: 6ae55b8b0b1f
Revises: 30f815c2477d
Create Date: 2026-12-16 22:52:34.174793

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '6ae55b8b0b1f'
down_revision = '30f815c2477d'
branch_labels = None
depends_on = None


def upgrade():
    #Campaign membership roles
    op.create_check_constraint(
            "check_valid_campaign_role",
            "campaign_memberships",
            "role IN ('player', 'dm')"
        )

    #Ruleset Validation
    op.create_check_constraint(
        "check_ruleset_name_not_empty",
        "rulesets",
        "length(trim(name)) > 0", 
        )

    op.create_check_constraint(
        "check_ruleset_key_not_empty",
        "rulesets",
        "length(trim(key)) > 0", 
        )

    #Campaign Calidation
    op.create_check_constraint(
        "check_campaign_name_not_empty",
        "campaigns",
        "length(trim(name)) > 0", 
    )
    
    #User Validation
    op.create_check_constraint(
        "check_valid_username",
        "users",
        "length(trim(username)) > 0", 
    )

    op.create_check_constraint(
        "check_valid_email",
        "users",
        "length(trim(email)) > 0", 
    )

    #Character Validation
    op.create_check_constraint(
        "check_character_name_not_empty",
        "characters",
        "length(trim(name)) > 0", 
    )


def downgrade():

    #Campaign membership roles
    op.drop_constraint(
        "check_valid_campaign_role",
        "campaign_memberships",
        type_="check"
    )


    #Ruleset Validation
    op.drop_constraint(
        "check_ruleset_name_not_empty",
        "rulesets",
        type_="check"
    )

    op.drop_constraint(
        "check_ruleset_key_not_empty",
        "rulesets",
        type_="check"
    )


    #Campaign Validation
    op.drop_constraint(
        "check_campaign_name_not_empty",
        "campaigns",
        type_="check"
    )
    
    #User Validation
    op.drop_constraint(
        "check_valid_username",
        "users",
        type_="check"
    )

    op.drop_constraint(
        "check_valid_email",
        "users",
        type_="check"
    )


    #Character Validation
    op.drop_constraint(
        "check_character_name_not_empty",
        "characters",
        type_="check"
    ) 
