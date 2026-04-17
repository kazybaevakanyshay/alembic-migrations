"""Change price from Float to Integer

Revision ID: e84c44bfe4ff
Revises: 43b155b48a77
Create Date: 2026-04-17 23:14:18.390724

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e84c44bfe4ff'
down_revision: Union[str, Sequence[str], None] = '43b155b48a77'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
