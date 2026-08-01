"""add_ix_expenses_user_currency

Revision ID: 894aa1a7cb0e
Revises: cfed4e2644b9
Create Date: 2026-08-01 16:36:41.598616

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "894aa1a7cb0e"
down_revision: Union[str, Sequence[str], None] = "cfed4e2644b9"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_index(
        "ix_expenses_user_currency",
        "expenses",
        ["user_id", "currency_code"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index("ix_expenses_user_currency", table_name="expenses")
