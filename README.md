
# Student Management System — SQLAlchemy ORM

A command-line Student Management System built with Python, SQLAlchemy ORM and SQLite. The application allows users to manage student records through an interactive menu while maintaining persistent database storage.

## Features

- Add new students
- Retrieve students by ID
- View all registered students
- Search students by course
- Case-insensitive course searching
- Update student information
- Delete students with confirmation
- Input validation
- Exception handling and transaction rollback
- Interactive command-line menu
- Persistent database storage

## Technologies Used

- Python 3.14
- SQLAlchemy ORM
- SQLite
- Git and GitHub

## Project Structure

    Student-Management-ORM/
    ├── database.py
    ├── models.py
    ├── crud.py
    ├── validators.py
    ├── utils.py
    ├── main.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Installation

1. Download or clone the repository.

2. Create a virtual environment:

       python -m venv .venv

3. Activate the virtual environment on Windows:

       .\.venv\Scripts\Activate.ps1

4. Install the required dependencies:

       python -m pip install -r requirements.txt

5. Run the application:

       python main.py

The SQLite database is automatically created when the application starts.

## Application Menu

    ==========================================
           STUDENT MANAGEMENT SYSTEM
             Powered by SQLAlchemy ORM
                    Version 1.0
    ==========================================
    [1] Add Student
    [2] Find Student by ID
    [3] View All Students
    [4] Search Students by Course
    [5] Update Student
    [6] Delete Student
    [7] Exit System
    ==========================================

## Technical Concepts

This project demonstrates practical knowledge of:

- Object-Relational Mapping (ORM)
- Relational database management
- CRUD operations
- Database sessions and transactions
- Conditional database queries
- Modular programming
- Separation of concerns
- Dictionary dispatch
- Python type hints
- Context managers
- Exception handling
- Input validation
- DRY programming principles

## Future Improvements

- PostgreSQL integration
- REST API integration using FastAPI
- Authentication and authorization
- Automated testing using Pytest
- Web-based user interface

## Author

Richard Shima Setlale

Computer Science and Mathematics Student | Aspiring Backend Developer
