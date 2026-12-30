import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from getpass import getpass

from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError

from database import SessionLocal
from models.user import User
from models.institution import Institution
from models.student import Student
from models.teacher import Teacher
from core.security import hash_password


def create_admin():
    db: Session = SessionLocal()

    try:
        print("\n=== EduPulse Initial Admin Setup ===\n")

        institution_id = int(input("Institution ID: "))

        institution = db.get(Institution, institution_id)

        if not institution or institution.is_active is False:
            print("Invalid or inactive institution.")
            return

        email = input("Admin email: ").strip().lower()

        existing = db.query(User).filter(
            func.lower(User.email) == email
        ).first()

        if existing:
            print("This email is already registered.")
            return

        password = getpass("Create admin password: ")
        confirm_password = getpass("Confirm password: ")

        if len(password) < 8 or len(password) > 128:
            print("Password must be 8–128 characters.")
            return

        if password != confirm_password:
            print("Passwords do not match.")
            return

        admin = User(
            institution_id=institution_id,
            email=email,
            password_hash=hash_password(password),
            role="admin",
            student_id=None,
            teacher_id=None
        )

        db.add(admin)
        db.commit()
        db.refresh(admin)

        print("\nAdmin account created successfully!")
        print(f"User ID: {admin.user_id}")
        print(f"Email: {admin.email}")
        print(f"Institution: {institution.institution_name}")

    except IntegrityError:
        db.rollback()
        print("Database constraint error. Check whether this email already exists.")

    except ValueError:
        print("Please enter a valid institution ID.")

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
