"""Initial Itinera schema."""
from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("users", sa.Column("id", sa.Integer, primary_key=True), sa.Column("username", sa.String(100), nullable=False, unique=True), sa.Column("password_hash", sa.String(255), nullable=False), sa.Column("full_name", sa.String(150), nullable=False, server_default=""), sa.Column("is_active", sa.Boolean, nullable=False, server_default=sa.true()))
    op.create_table("clients", sa.Column("id", sa.Integer, primary_key=True), sa.Column("full_name", sa.String(150), nullable=False), sa.Column("phone", sa.String(40), nullable=False), sa.Column("email", sa.String(255)), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_clients_full_name", "clients", ["full_name"]); op.create_index("ix_clients_phone", "clients", ["phone"])
    op.create_table("companions", sa.Column("id", sa.Integer, primary_key=True), sa.Column("client_id", sa.Integer, sa.ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False), sa.Column("full_name", sa.String(150), nullable=False), sa.Column("relationship_label", sa.String(80), nullable=False))
    op.create_table("inquiries", sa.Column("id", sa.Integer, primary_key=True), sa.Column("client_id", sa.Integer, sa.ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False), sa.Column("destination", sa.String(180), nullable=False), sa.Column("tentative_date", sa.Date), sa.Column("stage", sa.String(24), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False), sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_inquiries_stage", "inquiries", ["stage"])
    op.create_table("interactions", sa.Column("id", sa.Integer, primary_key=True), sa.Column("client_id", sa.Integer, sa.ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False), sa.Column("author_id", sa.Integer, sa.ForeignKey("users.id", ondelete="RESTRICT"), nullable=False), sa.Column("kind", sa.String(30), nullable=False), sa.Column("content", sa.String(2000), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_interactions_client_created", "interactions", ["client_id", "created_at"])
    op.create_table("reminders", sa.Column("id", sa.Integer, primary_key=True), sa.Column("client_id", sa.Integer, sa.ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False), sa.Column("inquiry_id", sa.Integer, sa.ForeignKey("inquiries.id", ondelete="RESTRICT")), sa.Column("due_date", sa.Date, nullable=False), sa.Column("done", sa.Boolean, nullable=False, server_default=sa.false()), sa.Column("done_at", sa.DateTime(timezone=True)))
    op.create_index("ix_reminders_due_done", "reminders", ["due_date", "done"])

def downgrade():
    for table in ("reminders", "interactions", "inquiries", "companions", "clients", "users"):
        op.drop_table(table)
