"""create initial database tables

Revision ID: 532cd1b5ee70
Revises: e880db8cf373
Create Date: 2026-12-05 10:08:49.211054

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '532cd1b5ee70'
down_revision: Union[str, Sequence[str], None] = 'e880db8cf373'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
