import csv
import os
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_data_directory():
    data_dir = "./data"
    os.makedirs(data_dir, exist_ok=True)
    return data_dir

def create_sample_logins(data_dir):
    """Create sample login data"""
    logins_file = os.path.join(data_dir, "logins.csv")
    
    logins = [
        {'email_id': 'john.student@mycsu.edu', 'password': hash_password('password123'), 'role': 'student'},
        {'email_id': 'jane.student@mycsu.edu', 'password': hash_password('password123'), 'role': 'student'},
        {'email_id': 'bob.student@mycsu.edu', 'password': hash_password('password123'), 'role': 'student'},
        {'email_id': 'professor.smith@mycsu.edu', 'password': hash_password('password123'), 'role': 'professor'},
        {'email_id': 'professor.jones@mycsu.edu', 'password': hash_password('password123'), 'role': 'professor'},
    ]
    
    with open(logins_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['email_id', 'password', 'role'])
        writer.writeheader()
        writer.writerows(logins)
    
    print(f"Created sample logins in {logins_file}")

def create_sample_students(data_dir):
    """Create sample student data"""
    students_file = os.path.join(data_dir, "students.csv")
    
    students = [
        {'email_id': 'john.student@mycsu.edu', 'first_name': 'John', 'last_name': 'Smith', 'courses': 'DATA201,DATA200'},
        {'email_id': 'jane.student@mycsu.edu', 'first_name': 'Jane', 'last_name': 'Doe', 'courses': 'DATA201,DATA202'},
        {'email_id': 'bob.student@mycsu.edu', 'first_name': 'Bob', 'last_name': 'Johnson', 'courses': 'DATA200,DATA202'},
    ]
    
    with open(students_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['email_id', 'first_name', 'last_name', 'courses'])
        writer.writeheader()
        writer.writerows(students)
    
    print(f"Created sample students in {students_file}")

def create_sample_courses(data_dir):
    """Create sample course data"""
    courses_file = os.path.join(data_dir, "courses.csv")
    
    courses = [
        {'course_id': 'DATA201', 'course_name': 'Intro to Databases', 'credits': '3'},
        {'course_id': 'DATA200', 'course_name': 'Data Science Programming', 'credits': '4'},
        {'course_id': 'DATA202', 'course_name': 'Calculus I', 'credits': '4'}
    ]
    
    with open(courses_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['course_id', 'course_name', 'credits'])
        writer.writeheader()
        writer.writerows(courses)
    
    print(f"Created sample courses in {courses_file}")

def create_sample_professors(data_dir):
    """Create sample professor data"""
    professors_file = os.path.join(data_dir, "professors.csv")
    
    professors = [
        {'email_id': 'professor.smith@mycsu.edu', 'first_name': 'Michael', 'last_name': 'Smith', 'courses': 'DATA201,DATA200'},
        {'email_id': 'professor.jones@mycsu.edu', 'first_name': 'Sarah', 'last_name': 'Jones', 'courses': 'DATA200,DATA202'},
    ]
    
    with open(professors_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['email_id', 'first_name', 'last_name', 'courses'])
        writer.writeheader()
        writer.writerows(professors)
    
    print(f"Created sample professors in {professors_file}")

def create_sample_grades(data_dir):
    """Create sample grade data"""
    grades_file = os.path.join(data_dir, "grades.csv")
    
    grades = [
        {'email_id': 'john.student@mycsu.edu', 'course_id': 'DATA201', 'grades': 'A', 'marks': '95'},
        {'email_id': 'john.student@mycsu.edu', 'course_id': 'DATA200', 'grades': 'B', 'marks': '87'},
        {'email_id': 'jane.student@mycsu.edu', 'course_id': 'DATA201', 'grades': 'A', 'marks': '98'},
        {'email_id': 'jane.student@mycsu.edu', 'course_id': 'DATA202', 'grades': 'A', 'marks': '94'},
        {'email_id': 'bob.student@mycsu.edu', 'course_id': 'DATA200', 'grades': 'B', 'marks': '85'},
        {'email_id': 'bob.student@mycsu.edu', 'course_id': 'DATA202', 'grades': 'C', 'marks': '76'},
    ]
    
    with open(grades_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['email_id', 'course_id', 'grades', 'marks'])
        writer.writeheader()
        writer.writerows(grades)
    
    print(f"Created sample grades in {grades_file}")

def main():
    data_dir = create_data_directory()    
    create_sample_logins(data_dir)
    create_sample_students(data_dir)
    create_sample_courses(data_dir)
    create_sample_professors(data_dir)
    create_sample_grades(data_dir)
    
    print("\nSample Login Credentials:")
    print("Students:")
    print("  Email: john.student@mycsu.edu | Password: password123")
    print("  Email: jane.student@mycsu.edu | Password: password123")
    print("  Email: bob.student@mycsu.edu | Password: password123")
    print("\nProfessors:")
    print("  Email: professor.smith@mycsu.edu | Password: password123")
    print("  Email: professor.jones@mycsu.edu | Password: password123")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
