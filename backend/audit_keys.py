
from sqlalchemy import inspect, text

from database import Base, engine

# Register all 25 models
import models.institution
import models.academic_session
import models.department
import models.program
import models.academic_year
import models.semester
import models.division
import models.subject
import models.subject_offering
import models.teacher
import models.student
import models.teacher_assignment
import models.student_enrollment
import models.assessment
import models.student_attempt
import models.question
import models.student_answer
import models.topic
import models.assessment_result
import models.quiz_activity_log
import models.academic_readiness
import models.notification
import models.marks_audit_log
import models.learning_resource
import models.student_topic_gap


inspector = inspect(engine)

# Read identity settings directly from PostgreSQL
with engine.connect() as connection:
    rows = connection.execute(text("""
        SELECT
            table_name,
            column_name,
            is_identity,
            identity_generation
        FROM information_schema.columns
        WHERE table_schema = 'public'
    """)).mappings().all()

db_identity = {
    (row["table_name"], row["column_name"]): (
        row["is_identity"],
        row["identity_generation"]
    )
    for row in rows
}

print("\n========== PRIMARY KEY & IDENTITY AUDIT ==========\n")

issues = []
checked = 0

for table_name, table in sorted(Base.metadata.tables.items()):
    checked += 1

    # Primary key declared in SQLAlchemy
    model_pk = [
        column.name
        for column in table.primary_key.columns
    ]

    # Primary key present in PostgreSQL
    db_pk_info = inspector.get_pk_constraint(
        table_name,
        schema="public"
    )
    db_pk = db_pk_info.get("constrained_columns") or []

    if set(model_pk) != set(db_pk):
        issues.append(
            f"{table_name}: PK mismatch | "
            f"Model={model_pk} | DB={db_pk}"
        )

    # Compare identity settings for every column
    for column in table.columns:
        model_identity = column.identity

        expected_always = (
            model_identity.always if model_identity else None
        )

        db_is_identity, db_generation = db_identity.get(
            (table_name, column.name),
            ("NO", None)
        )

        actual_always = (
            db_generation == "ALWAYS"
            if db_is_identity == "YES"
            else None
        )

        if expected_always != actual_always:
            issues.append(
                f"{table_name}.{column.name}: "
                f"Identity mismatch | "
                f"Model={expected_always} | "
                f"DB={db_generation if db_is_identity == 'YES' else 'NONE'}"
            )

if issues:
    print("ISSUES FOUND:\n")
    for issue in issues:
        print("-", issue)
else:
    print("ALL CHECKS PASSED!")
    print("Primary keys and identity settings match.")

print(f"\nTables checked: {checked}")
print(f"Issues found: {len(issues)}")
print("\n===============================================\n")
