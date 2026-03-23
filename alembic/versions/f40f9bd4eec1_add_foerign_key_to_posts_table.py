"""add foerign key to posts table

Revision ID: f40f9bd4eec1
Revises: aef9f67bf9ed
Create Date: 2026-03-23 09:36:19.261179

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f40f9bd4eec1'
down_revision: Union[str, Sequence[str], None] = 'aef9f67bf9ed'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts', sa.Column('owner_id', sa.Integer(), nullable=False))
    op.create_foreign_key('posts_users_fk', source_table="posts", referent_table="users", local_cols=['owner_id'], remote_cols=['id'], ondelete='CASCADE')
    """Upgrade schema."""
    pass


def downgrade():
    op.drop_constraint('post_users_fk', table_name="posts")
    op.drop_column('posts', 'owner_id')
    """Downgrade schema."""
    pass
