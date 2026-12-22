"""create accounts and expenses

Revision ID: 0001
Revises:
Create Date: 2026-12-22 11:21:31.797109

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0001'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('accounts',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        mysql_engine='InnoDB'
    )
    op.create_table('expenses',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('account_id', sa.Integer(), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('vendor', sa.String(length=255), nullable=False),
        sa.Column('amount', sa.DECIMAL(precision=12, scale=2), nullable=False),
        sa.Column('note', sa.Text(), nullable=True),
        sa.CheckConstraint('amount > 0', name='ck_expenses_positive_amount'),
        sa.CheckConstraint('length(trim(vendor)) > 0', name='ck_expenses_vendor'),
        sa.ForeignKeyConstraint(['account_id'], ['accounts.id']),
        sa.PrimaryKeyConstraint('id'),
        mysql_engine='InnoDB'
    )
    op.create_index('ix_expenses_account_date_id', 'expenses', ['account_id', 'date', 'id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('expenses')
    op.drop_table('accounts')
