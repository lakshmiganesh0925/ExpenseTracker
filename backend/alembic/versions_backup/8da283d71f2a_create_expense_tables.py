"""create expense tables

Revision ID: 8da283d71f2a
Revises: 532cd1b5ee70
Create Date: 2026-12-05 10:23:41.799698

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8da283d71f2a'
down_revision: Union[str, Sequence[str], None] = '532cd1b5ee70'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
