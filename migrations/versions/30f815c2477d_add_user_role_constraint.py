"""Add user role constraint

Revision ID: 30f815c2477d
Revises: 4383b1f2a61c
Create Date: 2026-12-16 22:24:54.938446

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '30f815c2477d'
down_revision = '4383b1f2a61c'
branch_labels = None
depends_on = None


def upgrade():
    op.create_check_constraint(
        "check_valid_user_role",
        "users",
        "role IN ('user', 'superuser')"
    )
    pass


def downgrade():
    op.drop_constraint(
        "check_valid_user_role",
        "users",
        type_="check"
    )
    pass
