from models import Student


def display_student(
    student: Student,
    title: str = "STUDENT INFORMATION"
) -> None:

    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)

    print(f"Student ID : {student.id}")
    print(f"Name       : {student.name}")
    print(f"Age        : {student.age}")
    print(f"Course     : {student.course}")

    print("=" * 50)

def display_students(
    students: list[Student],
    title: str = "ALL STUDENTS"
) -> None:

    if not students:
        print("\nNo students found.")
        return

    print("\n" + "=" * 85)
    print(title.center(85))
    print("=" * 85)

    print(f"{'ID':<8}{'Name':<30}{'Age':<7}{'Course':<40}")
    print("-" * 85)

    for student in students:
        print(
            f"{student.id:<8}"
            f"{str(student.name):<30.30}"
            f"{str(student.age):<7}"
            f"{str(student.course):<40.40}"
        )

    print("=" * 85)
    print(f"Total Students: {len(students)}")
    print("=" * 85)

