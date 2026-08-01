"""add_expenses_spent_at

Revision ID: dbccf8d4ad34
Revises: 894aa1a7cb0e
Create Date: 2026-08-01 16:52:46.383296

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "dbccf8d4ad34"
down_revision: Union[str, Sequence[str], None] = "894aa1a7cb0e"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table("expenses") as batch_op:
        batch_op.add_column(sa.Column("spent_at", sa.String(), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("expenses") as batch_op:
        batch_op.drop_column("spent_at")
