from database import SessionLocal
from models import Student
from sqlalchemy import select, func
from sqlalchemy.exc import SQLAlchemyError
from validators import (
    validate_id,
    validate_name,
    validate_age,
    validate_course
)

from utils import display_student, display_students
# ==========================================
# CREATE STUDENT
# ==========================================
def add_students() -> None:

    print("\n" + "=" * 50)
    print("ADD NEW STUDENT".center(50))
    print("=" * 50)

    name = validate_name()
    age = validate_age()
    course = validate_course()

    with SessionLocal() as session:
        try:
            student = Student(
                name=name,
                age=age,
                course=course
            )

            session.add(student)
            session.commit()

        except SQLAlchemyError:
            session.rollback()
            print("\nDatabase error. Unable to add student.")
            return

        print("\nStudent added successfully.")


# ==========================================
# GET STUDENT BY ID
# ==========================================

def get_student() -> None:

    student_id = validate_id()

    with SessionLocal() as session:
        try:
            student = session.get(Student, student_id)

            if student is None:
                print(f"\nStudent with ID {student_id} not found.")
                return

            display_student(student)

        except SQLAlchemyError:
            print("\nDatabase error. Unable to retrieve student.")


# ==========================================
# VIEW ALL STUDENTS
# ==========================================

def view_students() -> None:

    with SessionLocal() as session:
        try:
            students = session.scalars(
                select(Student).order_by(Student.id)
            ).all()

            display_students(students)

        except SQLAlchemyError:
            print("\nDatabase error. Unable to retrieve students.")


# ==========================================
# SEARCH STUDENTS BY COURSE
# ==========================================

def search_student() -> None:

    course_name = validate_course()

    with SessionLocal() as session:
        try:
            students = session.scalars(
                select(Student)
                .where(
                    func.lower(Student.course) == course_name.lower()
                )
                .order_by(Student.id)
            ).all()

            if not students:
                print(f"\nNo students found studying {course_name}.")
                return

            display_students(
                students,
                title=f"SEARCH RESULTS: {course_name}"
            )

        except SQLAlchemyError:
            print("\nDatabase error. Unable to search students.")


# ==========================================
# UPDATE STUDENT
# ==========================================

def update_student() -> None:

    student_id = validate_id()

    with SessionLocal() as session:
        try:
            student = session.get(Student, student_id)

            if student is None:
                print(f"\nStudent with ID {student_id} not found.")
                return

            display_student(
                student,
                title="CURRENT STUDENT INFORMATION"
            )

            name = validate_name("Enter new name: ")
            age = validate_age("Enter new age: ")
            course = validate_course("Enter new course: ")

            student.name = name
            student.age = age
            student.course = course

            session.commit()

        except SQLAlchemyError:
            session.rollback()
            print("\nDatabase error. Unable to update student.")
            return

        print("\n" + "=" * 50)
        print("STUDENT UPDATED SUCCESSFULLY".center(50))
        print("=" * 50)
        print(f"Student ID : {student_id}")
        print(f"Name       : {name}")
        print(f"Age        : {age}")
        print(f"Course     : {course}")
        print("=" * 50)


# ==========================================
# DELETE STUDENT
# ==========================================

def delete_student() -> None:

    student_id = validate_id()

    with SessionLocal() as session:
        try:
            student = session.get(Student, student_id)

            if student is None:
                print(f"\nStudent with ID {student_id} not found.")
                return

            display_student(student)

            while True:
                confirm = input(
                    "\nConfirm deletion (yes/no): "
                ).strip().lower()

                match confirm:
                    case "yes":
                        session.delete(student)
                        session.commit()
                        print("\nStudent deleted successfully.")
                        return

                    case "no":
                        print("\nDeletion cancelled.")
                        return

                    case _:
                        print("Please enter yes or no.")

        except SQLAlchemyError:
            session.rollback()
            print("\nDatabase error. Unable to delete student.")
