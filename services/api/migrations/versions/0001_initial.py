"""Initial database schema (idempotent)."""

from __future__ import annotations

from alembic import op

# revision identifiers, used by Alembic.
revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            email VARCHAR(255),
            full_name VARCHAR(255),
            hashed_password VARCHAR(255),
            role VARCHAR(32),
            is_active BOOLEAN,
            reset_token VARCHAR(255),
            reset_token_expires_at TIMESTAMP WITHOUT TIME ZONE,
            created_at TIMESTAMP WITHOUT TIME ZONE,
            updated_at TIMESTAMP WITHOUT TIME ZONE
        );
        """
    )
    op.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS email VARCHAR(255);")
    op.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS full_name VARCHAR(255);")
    op.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS hashed_password VARCHAR(255);")
    op.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS role VARCHAR(32);")
    op.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS is_active BOOLEAN;")
    op.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS reset_token VARCHAR(255);")
    op.execute(
        "ALTER TABLE users ADD COLUMN IF NOT EXISTS reset_token_expires_at "
        "TIMESTAMP WITHOUT TIME ZONE;"
    )
    op.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS created_at TIMESTAMP WITHOUT TIME ZONE;")
    op.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP WITHOUT TIME ZONE;")
    op.execute("CREATE UNIQUE INDEX IF NOT EXISTS ix_users_email ON users (email);")

    op.execute(
        """
        CREATE TABLE IF NOT EXISTS monitors (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255),
            url VARCHAR(1024),
            method VARCHAR(16),
            interval_seconds INTEGER,
            timeout_seconds INTEGER,
            enabled BOOLEAN,
            owner_id INTEGER,
            next_run_at TIMESTAMP WITHOUT TIME ZONE,
            last_checked_at TIMESTAMP WITHOUT TIME ZONE,
            last_status_code INTEGER,
            last_latency_ms INTEGER,
            last_outcome VARCHAR(16),
            consecutive_failures INTEGER,
            created_at TIMESTAMP WITHOUT TIME ZONE,
            updated_at TIMESTAMP WITHOUT TIME ZONE
        );
        """
    )
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS name VARCHAR(255);")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS url VARCHAR(1024);")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS method VARCHAR(16);")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS interval_seconds INTEGER;")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS timeout_seconds INTEGER;")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS enabled BOOLEAN;")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS owner_id INTEGER;")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS next_run_at TIMESTAMP WITHOUT TIME ZONE;")
    op.execute(
        "ALTER TABLE monitors ADD COLUMN IF NOT EXISTS last_checked_at TIMESTAMP WITHOUT TIME ZONE;"
    )
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS last_status_code INTEGER;")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS last_latency_ms INTEGER;")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS last_outcome VARCHAR(16);")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS consecutive_failures INTEGER;")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS created_at TIMESTAMP WITHOUT TIME ZONE;")
    op.execute("ALTER TABLE monitors ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP WITHOUT TIME ZONE;")
    op.execute("CREATE INDEX IF NOT EXISTS ix_monitors_name ON monitors (name);")
    op.execute("CREATE INDEX IF NOT EXISTS ix_monitors_next_run_at ON monitors (next_run_at);")
    op.execute("CREATE INDEX IF NOT EXISTS ix_monitors_owner_id ON monitors (owner_id);")
    op.execute(
        """
        DO $$
        BEGIN
            IF NOT EXISTS (
                SELECT 1 FROM pg_constraint WHERE conname = 'monitors_owner_id_fkey'
            ) THEN
                ALTER TABLE monitors
                ADD CONSTRAINT monitors_owner_id_fkey
                FOREIGN KEY (owner_id) REFERENCES users(id);
            END IF;
        END $$;
        """
    )

    op.execute(
        """
        CREATE TABLE IF NOT EXISTS monitor_checks (
            id SERIAL PRIMARY KEY,
            monitor_id INTEGER NOT NULL,
            occurred_at TIMESTAMP WITHOUT TIME ZONE NOT NULL,
            outcome VARCHAR(16) NOT NULL,
            status_code INTEGER,
            latency_ms INTEGER,
            error_message VARCHAR(1024)
        );
        """
    )
    op.execute("ALTER TABLE monitor_checks ADD COLUMN IF NOT EXISTS monitor_id INTEGER;")
    op.execute(
        "ALTER TABLE monitor_checks ADD COLUMN IF NOT EXISTS occurred_at "
        "TIMESTAMP WITHOUT TIME ZONE;"
    )
    op.execute("ALTER TABLE monitor_checks ADD COLUMN IF NOT EXISTS outcome VARCHAR(16);")
    op.execute("ALTER TABLE monitor_checks ADD COLUMN IF NOT EXISTS status_code INTEGER;")
    op.execute("ALTER TABLE monitor_checks ADD COLUMN IF NOT EXISTS latency_ms INTEGER;")
    op.execute("ALTER TABLE monitor_checks ADD COLUMN IF NOT EXISTS error_message VARCHAR(1024);")
    op.execute("CREATE INDEX IF NOT EXISTS ix_monitor_checks_monitor_id ON monitor_checks (monitor_id);")
    op.execute("CREATE INDEX IF NOT EXISTS ix_monitor_checks_occurred_at ON monitor_checks (occurred_at);")
    op.execute(
        """
        DO $$
        BEGIN
            IF NOT EXISTS (
                SELECT 1 FROM pg_constraint WHERE conname = 'monitor_checks_monitor_id_fkey'
            ) THEN
                ALTER TABLE monitor_checks
                ADD CONSTRAINT monitor_checks_monitor_id_fkey
                FOREIGN KEY (monitor_id) REFERENCES monitors(id);
            END IF;
        END $$;
        """
    )


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS monitor_checks CASCADE;")
    op.execute("DROP TABLE IF EXISTS monitors CASCADE;")
    op.execute("DROP TABLE IF EXISTS users CASCADE;")
