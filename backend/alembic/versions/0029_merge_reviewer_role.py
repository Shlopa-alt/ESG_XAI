"""Роли: «рецензент» объединён с «исследователем» — у всех бывших рецензентов роль researcher

Исследователь теперь и ведёт проверки, и рецензирует. Колонка role — строка без
ограничения CHECK (native_enum=False), поэтому меняются только данные.

Revision ID: 0029
Revises: 0028
"""

from alembic import op

revision = "0029"
down_revision = "0028"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("UPDATE users SET role = 'researcher' WHERE role = 'reviewer'")


def downgrade() -> None:
    # Кто был рецензентом, после слияния не восстановить — роли остаются как есть
    pass
