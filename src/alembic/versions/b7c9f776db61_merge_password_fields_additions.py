"""merge password fields additions

Revision ID: b7c9f776db61
Revises: 31fe649b3dfe, e74559864b5d
Create Date: 2025-07-02 21:30:41.408165

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b7c9f776db61'
down_revision: Union[str, Sequence[str], None] = ('31fe649b3dfe', 'e74559864b5d')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
