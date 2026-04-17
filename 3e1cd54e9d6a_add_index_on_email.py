"""Add index on email

Revision ID: 3e1cd54e9d6a
Revises: 97dc2f226aeb
Create Date: 2026-04-17 23:28:34.684585

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3e1cd54e9d6a'
down_revision: Union[str, Sequence[str], None] = '97dc2f226aeb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
