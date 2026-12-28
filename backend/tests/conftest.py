
import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from database import Base, get_db
from models.institution import Institution
from models.department import Department
from main import app


TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")

if not TEST_DATABASE_URL:
    raise RuntimeError("TEST_DATABASE_URL is missing from .env")

test_engine = create_engine(TEST_DATABASE_URL)


@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    Institution.__table__.create(
        bind=test_engine,
        checkfirst=True
    )

    Department.__table__.create(
        bind=test_engine,
        checkfirst=True
    )

    yield

    test_engine.dispose()


@pytest.fixture
def client():
    connection = test_engine.connect()
    transaction = connection.begin()

    def override_get_db():
        db = Session(
            bind=connection,
            join_transaction_mode="create_savepoint"
        )
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    transaction.rollback()
    connection.close()
