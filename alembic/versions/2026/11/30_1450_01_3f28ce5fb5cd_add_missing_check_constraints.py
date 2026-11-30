"""add missing check constraints

Revision ID: 3f28ce5fb5cd
Revises: ddd3d2de6099
Create Date: 2026-11-30 14:50:01.102875+00:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import column, func


# revision identifiers, used by Alembic.
revision: str = '3f28ce5fb5cd'
down_revision: Union[str, Sequence[str], None] = 'ddd3d2de6099'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_check_constraint("check_category_type", "categories", "category_type IN ('income', 'expense')")
    op.create_check_constraint("check_positive_amount", "transactions", "amount > 0")
    op.create_check_constraint("check_transaction_type", "transactions", "transaction_type IN ('income', 'expense')")
   


def downgrade() -> None:
    """Downgrade schema."""
    
    op.drop_constraint("check_transaction_type", "transactions", type_="check")
    op.drop_constraint("check_positive_amount", "transactions", type_="check")
    op.drop_constraint("check_category_type", "categories", type_="check")
