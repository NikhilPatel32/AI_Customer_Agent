from contextlib import contextmanager

from app.db.postgres import SessionLocal


@contextmanager
def get_session():
    """
    Scoped SQLAlchemy session for use inside LangGraph nodes,
    which are plain functions and don't get a session injected
    by FastAPI's Depends().
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
