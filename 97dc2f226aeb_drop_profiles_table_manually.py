from alembic import op
import sqlalchemy as sa

revision = '97dc2f226aeb'
down_revision = 'e84c44bfe4ff'
branch_labels = None
depends_on = None

def upgrade():
    op.drop_table('profiles')

def downgrade():
    op.create_table('profiles',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=True),
        sa.Column('phone', sa.String(length=20), nullable=True),
        sa.Column('address', sa.String(length=200), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('user_id')
    )