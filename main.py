# the main interface for the student management system
from students import Students
from courses import Courses
from professors import Professors
from grades import Grades
from loginUser import Users

def main():
    # Initialize the system
    students = Students()
    courses = Courses()
    professors = Professors()
    grades = Grades()
    users = Users()

    print("Welcome to the Student Management System!")
    
    # Login
    email_id = input("Enter your email address to login with: ")
    password = input("Enter your password: ")
    if users.login(email_id, password):
        print("Login successful!")
        # Display user-specific options based on role
        current_user = users.current_user
        if current_user['role'] == 'student':
            print("Welcome, student! Here are your options:")
            # Display student options
        elif current_user['role'] == 'professor':
            print("Welcome, professor! Here are your options:")
            # Display professor options

    else:
        print("Login failed. Please check your email and password.")
    