"""add rooms

Revision ID: 3b33bcf51a96
Revises: f867b9e82f5a
Create Date: 2026-06-18 16:49:37.223444

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "3b33bcf51a96"
down_revision: Union[str, Sequence[str], None] = "f867b9e82f5a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "rooms",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("hotel_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("description", sa.String(), nullable=True),
        sa.Column("price", sa.Integer(), nullable=False),
        sa.Column("quantity", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["hotel_id"],
            ["hotels.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    op.drop_table("rooms")
