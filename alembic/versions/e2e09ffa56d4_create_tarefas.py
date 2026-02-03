
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from alembic import op
import sqlalchemy as sa



revision: str = 'e2e09ffa56d4'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column("tarefas", "concluida", server_default=sa.text("false"))
    op.alter_column("tarefas", "prioridade", server_default=sa.text("1"))
    op.alter_column("tarefas", "created_at", server_default=sa.text("now()"))
    


def downgrade() -> None:
    op.alter_column("tarefas", "created_at", server_default=None)
    op.alter_column("tarefas", "prioridade", server_default=None)
    op.alter_column("tarefas", "concluida", server_default=None)
    
