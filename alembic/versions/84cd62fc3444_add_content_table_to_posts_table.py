"""add content table to posts table

Revision ID: 84cd62fc3444
Revises: 9ccca4ea4901
Create Date: 2026-03-23 09:14:28.892045

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '84cd62fc3444'
down_revision: Union[str, Sequence[str], None] = '9ccca4ea4901'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
