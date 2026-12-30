from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from database import Base, DATABASE_URL
from models.institution import Institution
from models.academic_session import AcademicSession
from models.department import Department
from models.program import Program
from models.academic_year import AcademicYear
from models.semester import Semester
from models.division import Division
from models.subject import Subject
from models.subject_offering import SubjectOffering
from models.teacher import Teacher
from models.student import Student
from models.teacher_assignment import TeacherAssignment
from models.student_enrollment import StudentEnrollment
from models.assessment import Assessment
from models.student_attempt import StudentAttempt
from models.question import Question
from models.student_answer import StudentAnswer
from models.topic import Topic
from models.assessment_result import AssessmentResult
from models.quiz_activity_log import QuizActivityLog
from models.academic_readiness import AcademicReadiness
from models.notification import Notification
from models.marks_audit_log import MarksAuditLog
from models.learning_resource import LearningResource
from models.student_topic_gap import StudentTopicGap
from models.user import User
import models.indexes

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config
config.set_main_option(
    "sqlalchemy.url",
    DATABASE_URL.replace("%", "%%")
)

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
