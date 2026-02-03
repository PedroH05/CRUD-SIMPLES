"""add defaults to tarefas

Revision ID: c89f23f712d0
Revises: 4276af81dfb6
Create Date: 2026-02-02 17:13:43.007024

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c89f23f712d0'
down_revision: Union[str, Sequence[str], None] = '4276af81dfb6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
