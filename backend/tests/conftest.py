
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from fastapi.testclient import TestClient

from database import get_db
from main import app

from models.institution import Institution
from models.department import Department
from models.program import Program
from models.academic_year import AcademicYear
from models.academic_session import AcademicSession
from models.semester import Semester
from models.division import Division

from models.student import Student
from models.teacher import Teacher
from models.user import User

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")

if not TEST_DATABASE_URL:
    raise RuntimeError(
        "TEST_DATABASE_URL is missing from the project .env file."
    )

test_engine = create_engine(TEST_DATABASE_URL)


@pytest.fixture(scope="session", autouse=True)
def setup_test_database():

    Institution.__table__.create(
        bind=test_engine,
        checkfirst=True
    )

    Student.__table__.create(
    bind=test_engine,
    checkfirst=True
)

    Teacher.__table__.create(
    bind=test_engine,
    checkfirst=True
)

    User.__table__.create(
    bind=test_engine,
    checkfirst=True
)
    AcademicSession.__table__.create(
    bind=test_engine,
    checkfirst=True
)
    Department.__table__.create(
        bind=test_engine,
        checkfirst=True
    )

    Program.__table__.create(
        bind=test_engine,
        checkfirst=True
    )

    AcademicYear.__table__.create(
        bind=test_engine,
        checkfirst=True
    )
    Semester.__table__.create(bind=test_engine, checkfirst=True)
    Division.__table__.create(bind=test_engine, checkfirst=True)
    
    yield

    test_engine.dispose()


@pytest.fixture
def db_session():
    connection = test_engine.connect()
    transaction = connection.begin()

    db = Session(
        bind=connection,
        join_transaction_mode="create_savepoint"
    )

    try:
        yield db
    finally:
        db.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()