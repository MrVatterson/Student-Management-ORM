# ==========================================
# INPUT VALIDATION
# ==========================================

def validate_id() -> int:
    while True:
        try:
            student_id = int(input("Enter student ID: "))

            if student_id <= 0:
                print("Student ID must be greater than zero.")
                continue

            return student_id

        except ValueError:
            print("Please enter a valid integer.")


def validate_name(prompt: str = "Enter student name: ") -> str:
    while True:
        name = input(prompt).strip()

        if (
            not any(c.isalpha() for c in name)
            or not all(c.isalpha() or c in " -'" for c in name)
            or len(name) > 100
        ):
            print("Please enter a valid name.")
            continue

        return name


def validate_age(prompt: str = "Enter student age: ") -> int:
    while True:
        try:
            age = int(input(prompt))

            if not 1 <= age <= 120:
                print("Age must be between 1 and 120.")
                continue

            return age

        except ValueError:
            print("Age must be an integer.")


def validate_course(prompt: str = "Enter course name: ") -> str:
    while True:
        course = input(prompt).strip()

        if (
            not any(c.isalpha() for c in course)
            or not all(c.isalnum() or c in " -&/()" for c in course)
            or len(course) > 100
        ):
            print("Please enter a valid course name.")
            continue

        return course

