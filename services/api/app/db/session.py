from collections.abc import Generator
from pathlib import Path
import subprocess

from sqlmodel import Session, SQLModel, create_engine

from app.core.config import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session


def init_db() -> None:
    """Run database migrations to align schema with models."""
    project_root = Path(__file__).resolve().parents[2]  # /app
    alembic_ini = project_root / "alembic.ini"

    if not alembic_ini.exists():
        # Fallback for development if migrations are unavailable.
        SQLModel.metadata.create_all(bind=engine)
        return

    try:
        subprocess.run(
            ["alembic", "-c", str(alembic_ini), "upgrade", "head"],
            check=True,
            cwd=project_root,
        )
    except subprocess.CalledProcessError as exc:
        raise RuntimeError("Alembic migration failed") from exc
