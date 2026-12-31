from database import Base, engine
from sqlalchemy.exc import SQLAlchemyError
from typing import Callable

from crud import (
    add_students,
    get_student,
    view_students,
    search_student,
    update_student,
    delete_student
)


def display_menu() -> None:

    print("\n" + "=" * 50)
    print("STUDENT MANAGEMENT SYSTEM".center(50))
    print("Powered by SQLAlchemy ORM".center(50))
    print("Version 1.0".center(50))
    print("=" * 50)

    options = [
        "Add Student",
        "Find Student by ID",
        "View All Students",
        "Search Students by Course",
        "Update Student",
        "Delete Student",
        "Exit System"
    ]

    for index, option in enumerate(options, start=1):
        print(f"  [{index}] {option}")

    print("=" * 50)


def main() -> None:

    try:
        Base.metadata.create_all(bind=engine)

    except SQLAlchemyError:
        print("Unable to initialize the database.")
        return

    actions: dict[str, Callable[[], None]] = {
        "1": add_students,
        "2": get_student,
        "3": view_students,
        "4": search_student,
        "5": update_student,
        "6": delete_student
    }

    try:
        while True:
            display_menu()

            choice = input("\nSelect an option: ").strip()

            if choice == "7":
                break

            action = actions.get(choice)

            if action is None:
                print("\nInvalid option. Please select 1-7.")
                continue

            try:
                action()

            except KeyboardInterrupt:
                print("\nOperation cancelled.")

            input("\nPress Enter to return to the main menu...")

    except (KeyboardInterrupt, EOFError):
        print("\nClosing application...")

    finally:
        print("\nThank you for using Student Management System.")


if __name__ == "__main__":
    main()