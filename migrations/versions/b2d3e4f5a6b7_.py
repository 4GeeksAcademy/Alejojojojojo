"""Add people, planet and favorite tables

Revision ID: b2d3e4f5a6b7
Revises: a5cffa318ac2
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = 'b2d3e4f5a6b7'
down_revision = 'a5cffa318ac2'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'people',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=120), nullable=False),
        sa.Column('birth_year', sa.String(length=20), nullable=True),
        sa.Column('eye_color', sa.String(length=50), nullable=True),
        sa.Column('gender', sa.String(length=50), nullable=True),
        sa.Column('hair_color', sa.String(length=50), nullable=True),
        sa.Column('height', sa.String(length=10), nullable=True),
        sa.Column('mass', sa.String(length=10), nullable=True),
        sa.Column('skin_color', sa.String(length=50), nullable=True),
        sa.Column('homeworld', sa.String(length=120), nullable=True),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_table(
        'planet',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=120), nullable=False),
        sa.Column('climate', sa.String(length=100), nullable=True),
        sa.Column('diameter', sa.String(length=20), nullable=True),
        sa.Column('gravity', sa.String(length=50), nullable=True),
        sa.Column('orbital_period', sa.String(length=20), nullable=True),
        sa.Column('population', sa.String(length=30), nullable=True),
        sa.Column('rotation_period', sa.String(length=20), nullable=True),
        sa.Column('surface_water', sa.String(length=20), nullable=True),
        sa.Column('terrain', sa.String(length=100), nullable=True),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_table(
        'favorite',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('planet_id', sa.Integer(), nullable=True),
        sa.Column('people_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['user.id']),
        sa.ForeignKeyConstraint(['planet_id'], ['planet.id']),
        sa.ForeignKeyConstraint(['people_id'], ['people.id']),
        sa.PrimaryKeyConstraint('id'),
    )


def downgrade():
    op.drop_table('favorite')
    op.drop_table('planet')
    op.drop_table('people')