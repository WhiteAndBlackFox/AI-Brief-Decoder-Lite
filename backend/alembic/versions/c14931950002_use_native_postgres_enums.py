"""use native postgres enums for status and error_code

Revision ID: c14931950002
Revises: df2c7274172e
Create Date: 2026-07-17 07:59:49.125423

"""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "c14931950002"
down_revision: str | Sequence[str] | None = "df2c7274172e"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

run_status_enum = postgresql.ENUM("succeeded", "failed", name="run_status")
error_code_enum = postgresql.ENUM(
    "provider_error",
    "invalid_json",
    "schema_validation_error",
    "internal_error",
    name="error_code",
)


def upgrade() -> None:
    """Upgrade schema."""
    run_status_enum.create(op.get_bind(), checkfirst=True)
    error_code_enum.create(op.get_bind(), checkfirst=True)
    op.alter_column(
        "decode_runs",
        "status",
        type_=run_status_enum,
        postgresql_using="status::run_status",
    )
    op.alter_column(
        "decode_runs",
        "error_code",
        type_=error_code_enum,
        postgresql_using="error_code::error_code",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column("decode_runs", "status", type_=sa.String(length=20))
    op.alter_column("decode_runs", "error_code", type_=sa.String(length=64))
    error_code_enum.drop(op.get_bind(), checkfirst=True)
    run_status_enum.drop(op.get_bind(), checkfirst=True)
