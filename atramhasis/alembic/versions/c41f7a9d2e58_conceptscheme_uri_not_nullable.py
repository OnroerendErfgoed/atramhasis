"""conceptscheme.uri not nullable

Revision ID: c41f7a9d2e58
Revises: 29306f749043
Create Date: 2026-12-22 10:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "c41f7a9d2e58"
down_revision = "29306f749043"


def upgrade():
    with op.batch_alter_table("conceptscheme") as batch_op:
        batch_op.alter_column(
            "uri", existing_type=sa.String(length=512), nullable=False
        )


def downgrade():
    with op.batch_alter_table("conceptscheme") as batch_op:
        batch_op.alter_column("uri", existing_type=sa.String(length=512), nullable=True)
