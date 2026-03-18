# The main interface for the student management system
from students import Students
from courses import Courses
from professors import Professors
from grades import Grades
from loginUser import Users
import time

def main():
    """Main entry point for the CheckMyGrade application"""
    # Initialize the system
    students = Students()
    courses = Courses()
    professors = Professors()
    grades = Grades()
    users = Users()
    
    while True:
        print("\n1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("\nSelect an option (1-3): ").strip()
        
        if choice == '1':
            login_user(users, students, courses, professors, grades)
        elif choice == '2':
            register_user(users, students, professors)
        elif choice == '3':
            break
        else:
            print("Invalid option. Please try again.")

def register_user(users, students, professors):
    email = input("\nEnter email address: ").strip()
    
    if users.email_exists(email):
        print("Email already registered. Please use login or use another email.")
        return
    
    password = input("Enter password: ").strip()
    
    print("\nSelect role:")
    print("1. Student")
    print("2. Professor")
    role_choice = input("Select (1-2): ").strip()
    
    if role_choice == '1':
        role = 'student'
        # Create student entry
        first_name = input("Enter first name: ").strip()
        last_name = input("Enter last name: ").strip()
        
        student_data = {
            'email_id': email,
            'first_name': first_name,
            'last_name': last_name
        }
        students.add_new_student(student_data)
        
    elif role_choice == '2':
        role = 'professor'
        # Create professor entry
        first_name = input("Enter first name: ").strip()
        last_name = input("Enter last name: ").strip()
        
        professor_data = {
            'email_id': email,
            'first_name': first_name,
            'last_name': last_name
        }
        professors.add_new_professor(professor_data)
    else:
        print("Invalid role selection.")
        return
    
    if users.add_new_user(email, password, role):
        print(f"Registration successful! You can now login with your email.")
    else:
        print("Error in registration...")

def login_user(users, students, courses, professors, grades):
    email_id = input("\nEnter your email address: ").strip()
    password = input("Enter your password: ").strip()
    
    if users.login(email_id, password):
        print("\nLogin successful!")
        current_user = users.current_user
        role = current_user.get('role', '').lower()
        
        if role == 'student':
            student_menu(students, grades, courses, professors, users, email_id)
        elif role == 'professor':
            professor_menu(professors, students, grades, courses, users, email_id)
        else:
            print("Unknown user role.")
        
        users.logout()
        return
    else:
        print("Invalid email or password. Please try again.")
        return
    
def student_menu(students, grades, courses, professors, users, email_id):
    while True:
        print("STUDENT MENU")
        print("1. View My Grades")
        print("2. View Grades for Course")
        print("3. View All Courses")
        print("4. View Grade Statistics for Course")
        print("5. Sort Grades")
        print("6. Change Password")
        print("7. Logout")
        
        choice = input("\nSelect an option (1-7): ").strip()
        
        if choice == '1':
            view_my_grades(grades, email_id)
        
        elif choice == '2':
            search_grades_by_course(grades, email_id)
        
        elif choice == '3':
            courses.display_courses()
        
        elif choice == '4':
            view_statistics(grades)
        
        elif choice == '5':
            sort_student_grades(grades, email_id)
        
        elif choice == '6':
            change_password(users, email_id)
        
        elif choice == '7':
            break
        
        else:
            print("Invalid option. Please try again.")

def professor_menu(professors, students, grades, courses, users, email_id):
    while True:
        print("PROFESSOR MENU")
        print("1. View My Courses")
        print("2. View Students in a Course")
        print("3. Add Grade for Student")
        print("4. Modify Student Grade")
        print("5. Delete Student Grade")
        print("6. View Grades for Course")
        print("7. View Course Statistics")
        print("8. Sort Grades for Course")
        print("9. Search Courses")
        print("10. Add New Course")
        print("11. Modify Course")
        print("12. Delete Course")
        print("13. Manage Student Courses")
        print("14. Manage Professor Courses")
        print("15. Change Password")
        print("16. Logout")
        
        choice = input("\nSelect an option (1-16): ").strip()
        
        if choice == '1':
            view_professor_courses(professors, courses, email_id)
        
        elif choice == '2':
            view_course_students(students)
        
        elif choice == '3':
            add_student_grade(grades)
        
        elif choice == '4':
            modify_student_grade(grades)
        
        elif choice == '5':
            delete_student_grade(grades)
        
        elif choice == '6':
            search_grades_by_course(grades)
        
        elif choice == '7':
            view_statistics(grades)
        
        elif choice == '8':
            sort_course_grades(grades)
        
        elif choice == '9':
            search_courses(courses)
        
        elif choice == '10':
            add_new_course(courses)
        
        elif choice == '11':
            modify_course(courses)
        
        elif choice == '12':
            delete_course(courses)
        
        elif choice == '13':
            manage_student_courses(students, courses)
        
        elif choice == '14':
            manage_professor_courses(professors, courses)
        
        elif choice == '15':
            change_password(users, email_id)
        
        elif choice == '16':
            break
        
        else:
            print("Invalid option. Please try again.")

def view_my_grades(grades, email_id):
    start_time = time.time()
    student_grades = grades.get_grades_by_student(email_id)
    elapsed_time = time.time() - start_time
    
    if student_grades:
        print(f"\nYour Grades (Search completed in {elapsed_time:.6f} seconds)")
        print("-"*80)
        print(f"{'Course ID':<15} {'Grade':<10} {'Marks':<50}")
        print("-"*80)
        for grade in student_grades:
            marks_display = grade.get('marks', 'N/A')[:48] if len(str(grade.get('marks', ''))) > 48 else grade.get('marks', 'N/A')
            print(f"{grade.get('course_id', 'N/A'):<15} {grade.get('grades', 'N/A'):<10} {marks_display:<50}")
    else:
        print("No grades found for your account.")

def search_grades_by_course(grades, student_id=None):
    course_id = input("\nEnter course ID to search: ").strip()
    print("\n" + "-"*70)
    
    start_time = time.time()
    course_grades = grades.get_grades_by_course(course_id)
    elapsed_time = time.time() - start_time
    
    if course_grades:
        print(f"\nGrades for Course {course_id} (Search completed in {elapsed_time:.6f} seconds)")
        print("-"*70)
        print(f"{'Email ID':<20} {'Grade':<10} {'Marks':<50}")
        print("-"*70)
        for grade in course_grades:
            if student_id and grade.get('email_id') != student_id:
                continue
            marks_display = grade.get('marks', 'N/A')[:48] if len(str(grade.get('marks', ''))) > 48 else grade.get('marks', 'N/A')
            print(f"{grade.get('email_id', 'N/A'):<20} {grade.get('grades', 'N/A'):<10} {marks_display:<50}")
    else:
        print(f"No grades found for course {course_id}.")
    print(f"\nSearch Time: {elapsed_time:.6f} seconds")

def view_statistics(grades):
    course_id = input("\nEnter course ID for statistics: ").strip()
    
    print("\n" + "-"*70)
    print(f"Grade Statistics for Course {course_id}")
    print("-"*70)
    
    avg = grades.calculate_average(course_id)
    median = grades.calculate_median(course_id)
    
    if avg is not None:
        print(f"Average Score: {avg:.2f}")
    else:
        print("Average Score: No data available")
    
    if median is not None:
        print(f"Median Score: {median:.2f}")
    else:
        print("Median Score: No data available")

def sort_course_grades(grades):
    """Sort student grades for a course"""
    course_id = input("\nEnter course ID to sort: ").strip()
    
    print("\nSort by:")
    print("1. Average Mark (Ascending)")
    print("2. Average Mark (Descending)")
    print("3. Student Email (A-Z)")
    print("4. Grade Letter (A-F)")
    
    choice = input("Select option (1-4): ").strip()
    
    course_grades = grades.get_grades_by_course(course_id)
    if not course_grades:
        print(f"No grades found for course {course_id}.")
        return
    
    print("\n" + "-"*80)
    
    if choice == '1':
        start_time = time.time()
        sorted_grades = sorted(course_grades, key=lambda x: _get_average_from_marks(x.get('marks', '0')))
        elapsed_time = time.time() - start_time
        print(f"Sorted by Average Mark (Ascending) - Time: {elapsed_time:.6f} seconds")
    elif choice == '2':
        start_time = time.time()
        sorted_grades = sorted(course_grades, key=lambda x: _get_average_from_marks(x.get('marks', '0')), reverse=True)
        elapsed_time = time.time() - start_time
        print(f"Sorted by Average Mark (Descending) - Time: {elapsed_time:.6f} seconds")
    elif choice == '3':
        start_time = time.time()
        sorted_grades = sorted(course_grades, key=lambda x: x.get('email_id', ''))
        elapsed_time = time.time() - start_time
        print(f"Sorted by Email (A-Z) - Time: {elapsed_time:.6f} seconds")
    elif choice == '4':
        start_time = time.time()
        sorted_grades = sorted(course_grades, key=lambda x: x.get('grade', ''))
        elapsed_time = time.time() - start_time
        print(f"Sorted by Grade (A-F) - Time: {elapsed_time:.6f} seconds")
    else:
        print("Invalid option.")
        return
    
    print("-"*80)
    print(f"{'Email':<25} {'Grade':<8} {'Avg Mark':<12} {'Marks':<30}")
    print("-"*80)
    for grade in sorted_grades:
        avg_mark = _get_average_from_marks(grade.get('marks', '0'))
        marks_display = grade.get('marks', 'N/A')[:28] if len(str(grade.get('marks', ''))) > 28 else grade.get('marks', 'N/A')
        print(f"{grade.get('email_id', 'N/A'):<25} {grade.get('grades', 'N/A'):<8} {avg_mark:<12.2f} {marks_display:<30}")

def sort_student_grades(grades, email_id):
    print("\nSort by:")
    print("1. Marks (Ascending)")
    print("2. Marks (Descending)")
    print("3. Course (A-Z)")
    
    choice = input("Select option (1-3): ").strip()
    
    student_grades = grades.get_grades_by_student(email_id)
    if not student_grades:
        print("No grades to sort.")
        return
    
    print("\n" + "-"*80)
    
    if choice == '1':
        start_time = time.time()
        sorted_grades = sorted(student_grades, key=lambda x: _get_average_from_marks(x.get('marks', '0')))
        elapsed_time = time.time() - start_time
        print(f"Sorted by Marks (Ascending) - Time: {elapsed_time:.6f} seconds")
    elif choice == '2':
        start_time = time.time()
        sorted_grades = sorted(student_grades, key=lambda x: _get_average_from_marks(x.get('marks', '0')), reverse=True)
        elapsed_time = time.time() - start_time
        print(f"Sorted by Marks (Descending) - Time: {elapsed_time:.6f} seconds")
    elif choice == '3':
        start_time = time.time()
        sorted_grades = sorted(student_grades, key=lambda x: x.get('course_id', ''))
        elapsed_time = time.time() - start_time
        print(f"Sorted by Course (A-Z) - Time: {elapsed_time:.6f} seconds")
    else:
        print("Invalid option.")
        return
    
    print("-"*80)
    print(f"{'Course ID':<15} {'Grade':<10} {'Marks':<50}")
    print("-"*80)
    for grade in sorted_grades:
        marks_display = grade.get('marks', 'N/A')[:48] if len(str(grade.get('marks', ''))) > 48 else grade.get('marks', 'N/A')
        print(f"{grade.get('course_id', 'N/A'):<15} {grade.get('grades', 'N/A'):<10} {marks_display:<50}")

def view_professor_courses(professors, courses, email_id):
    professor_courses = professors.show_course_details_by_professor(email_id, courses.courses)
    
    if professor_courses:
        print("\n" + "-"*70)
        print(f"Your Courses")
        print("-"*70)
        print(f"{'Course ID':<15} {'Course Name':<30} {'Credits':<15}")
        print("-"*70)
        for course in professor_courses:
            print(f"{course.get('course_id', 'N/A'):<15} {course.get('course_name', 'N/A'):<30} {course.get('credits', 'N/A'):<15}")
    else:
        print("You are not assigned to any courses.")

def view_course_students(students):
    """View students enrolled in a course"""
    course_id = input("\nEnter course ID: ").strip()
    
    print("\n" + "-"*70)
    start_time = time.time()
    course_students = students.get_students_by_course(course_id)
    elapsed_time = time.time() - start_time
    
    if course_students:
        print(f"Students in Course {course_id} (Search Time: {elapsed_time:.6f} seconds)")
        print("-"*70)
        print(f"{'Email':<25} {'First Name':<15} {'Last Name':<15}")
        print("-"*70)
        for student in course_students:
            print(f"{student.get('email_id', 'N/A'):<25} {student.get('first_name', 'N/A'):<15} {student.get('last_name', 'N/A'):<15}")
    else:
        print(f"No students found in course {course_id}.")

def add_student_grade(grades):
    print("\n" + "-"*70)
    email = input("Enter student email: ").strip()
    course_id = input("Enter course ID: ").strip()
    
    try:
        mark = int(input("Enter mark (0-100): ").strip())
        if not (0 <= mark <= 100):
            print("Mark must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid mark input.")
        return
    
    if grades.add_new_mark(email, course_id, mark):
        print("Mark added successfully.")
    else:
        print("Failed to add mark.")

def modify_student_grade(grades):
    print("\n" + "-"*70)
    email = input("Enter student email: ").strip()
    course_id = input("Enter course ID: ").strip()
    
    marks_str = input("Enter marks (comma-separated, e.g. 85,90,88): ").strip()
    
    if grades.modify_marks(email, course_id, marks_str):
        print("Marks modified successfully.")
    else:
        print("Student grade not found or invalid marks format.")

def delete_student_grade(grades):
    """Delete a student grade"""
    print("\n" + "-"*70)
    email = input("Enter student email: ").strip()
    course_id = input("Enter course ID: ").strip()
    
    if grades.delete_grade(email, course_id):
        print("Grade deleted successfully.")
    else:
        print("Grade not found or deletion failed.")


def search_courses(courses):
    """Search for courses"""
    search_term = input("\nEnter search term (course ID or name): ").strip()
    
    print("\n" + "-"*70)
    start_time = time.time()
    results, elapsed_time = courses.search_courses(search_term)
    
    if results:
        print(f"Search Results (Time: {elapsed_time:.6f} seconds)")
        print("-"*70)
        print(f"{'Course ID':<15} {'Course Name':<30} {'Credits':<15}")
        print("-"*70)
        for course in results:
            print(f"{course.get('course_id', 'N/A'):<15} {course.get('course_name', 'N/A'):<30} {course.get('credits', 'N/A'):<15}")
    else:
        print(f"No courses found matching '{search_term}'.")
    print(f"\nSearch Time: {elapsed_time:.6f} seconds")

def add_new_course(courses):
    """Add a new course"""
    print("\n" + "-"*70)
    course_id = input("Enter course ID: ").strip()
    course_name = input("Enter course name: ").strip()
    credits = input("Enter credits: ").strip()
    
    course_data = {
        'course_id': course_id,
        'course_name': course_name,
        'credits': credits
    }
    
    if courses.add_new_course(course_data):
        print("Course added successfully.")
    else:
        print("Failed to add course.")

def delete_course(courses):
    """Delete a course"""
    course_id = input("\nEnter course ID to delete: ").strip()
    
    if courses.delete_new_course(course_id):
        print("Course deleted successfully.")
    else:
        print("Course not found or deletion failed.")

def modify_course(courses):
    """Modify an existing course"""
    print("\n" + "-"*70)
    course_id = input("Enter course ID to modify: ").strip()
    
    # Check if course exists
    if not courses.get_course_by_id(course_id):
        print(f"Course {course_id} not found.")
        return
    
    print("\nEnter new information (leave blank to keep current):")
    course_name = input("Enter course name: ").strip()
    credits = input("Enter credits: ").strip()
    
    updated_data = {}
    if course_name:
        updated_data['course_name'] = course_name
    if credits:
        updated_data['credits'] = credits
    
    if not updated_data:
        print("No changes made.")
        return
    
    if courses.modify_course_details(course_id, updated_data):
        print("Course modified successfully.")
    else:
        print("Failed to modify course.")

def manage_student_courses(students, courses):
    """Manage student course enrollment"""
    print("\n" + "-"*70)
    student_email = input("Enter student email: ").strip()
    
    # Get student info
    student = students.get_student_by_email(student_email)
    if not student:
        print(f"Student {student_email} not found.")
        return
    
    current_courses = student.get('courses', '')
    print(f"\nCurrent courses: {current_courses if current_courses else 'None'}")
    
    while True:
        print("\n1. Add course")
        print("2. Remove course")
        print("3. View all courses")
        print("4. Done")
        
        choice = input("Select option (1-4): ").strip()
        
        if choice == '1':
            # Add course
            course_id = input("Enter course ID to add: ").strip()
            if courses.get_course_by_id(course_id):
                current_list = [c.strip() for c in current_courses.split(',') if c.strip()]
                if course_id not in current_list:
                    current_list.append(course_id)
                    new_courses = ','.join(current_list)
                    updated_data = {'courses': new_courses}
                    if students.update_student_record(student_email, updated_data):
                        print(f"Course {course_id} added successfully.")
                        current_courses = new_courses
                    else:
                        print("Failed to add course.")
                else:
                    print(f"Student is already enrolled in {course_id}.")
            else:
                print(f"Course {course_id} not found.")
        
        elif choice == '2':
            # Remove course
            course_id = input("Enter course ID to remove: ").strip()
            current_list = [c.strip() for c in current_courses.split(',') if c.strip()]
            if course_id in current_list:
                current_list.remove(course_id)
                new_courses = ','.join(current_list)
                updated_data = {'courses': new_courses}
                if students.update_student_record(student_email, updated_data):
                    print(f"Course {course_id} removed successfully.")
                    current_courses = new_courses
                else:
                    print("Failed to remove course.")
            else:
                print(f"Student is not enrolled in {course_id}.")
        
        elif choice == '3':
            # View all courses
            print("\n" + "-"*70)
            courses_list = courses.courses
            if courses_list:
                print(f"{'Course ID':<15} {'Course Name':<30} {'Credits':<15}")
                print("-"*70)
                for course in courses_list:
                    print(f"{course.get('course_id', 'N/A'):<15} {course.get('course_name', 'N/A'):<30} {course.get('credits', 'N/A'):<15}")
            else:
                print("No courses available.")
        
        elif choice == '4':
            break
        
        else:
            print("Invalid option. Please try again.")

def manage_professor_courses(professors, courses):
    """Manage professor course assignment"""
    print("\n" + "-"*70)
    professor_email = input("Enter professor email: ").strip()
    
    # Get professor info
    professor = professors.get_professor_by_email(professor_email)
    if not professor:
        print(f"Professor {professor_email} not found.")
        return
    
    current_courses = professor.get('courses', '')
    print(f"\nCurrent courses: {current_courses if current_courses else 'None'}")
    
    while True:
        print("\n1. Add course")
        print("2. Remove course")
        print("3. View all courses")
        print("4. Done")
        
        choice = input("Select option (1-4): ").strip()
        
        if choice == '1':
            # Add course
            course_id = input("Enter course ID to add: ").strip()
            if courses.get_course_by_id(course_id):
                current_list = [c.strip() for c in current_courses.split(',') if c.strip()]
                if course_id not in current_list:
                    current_list.append(course_id)
                    new_courses = ','.join(current_list)
                    updated_data = {'courses': new_courses}
                    if professors.modify_professor_details(professor_email, updated_data):
                        print(f"Course {course_id} added successfully.")
                        current_courses = new_courses
                    else:
                        print("Failed to add course.")
                else:
                    print(f"Professor is already assigned to {course_id}.")
            else:
                print(f"Course {course_id} not found.")
        
        elif choice == '2':
            # Remove course
            course_id = input("Enter course ID to remove: ").strip()
            current_list = [c.strip() for c in current_courses.split(',') if c.strip()]
            if course_id in current_list:
                current_list.remove(course_id)
                new_courses = ','.join(current_list)
                updated_data = {'courses': new_courses}
                if professors.modify_professor_details(professor_email, updated_data):
                    print(f"Course {course_id} removed successfully.")
                    current_courses = new_courses
                else:
                    print("Failed to remove course.")
            else:
                print(f"Professor is not assigned to {course_id}.")
        
        elif choice == '3':
            # View all courses
            print("\n" + "-"*70)
            courses_list = courses.courses
            if courses_list:
                print(f"{'Course ID':<15} {'Course Name':<30} {'Credits':<15}")
                print("-"*70)
                for course in courses_list:
                    print(f"{course.get('course_id', 'N/A'):<15} {course.get('course_name', 'N/A'):<30} {course.get('credits', 'N/A'):<15}")
            else:
                print("No courses available.")
        
        elif choice == '4':
            break
        
        else:
            print("Invalid option. Please try again.")

def change_password(users, email_id):
    """Change user password"""
    print("\n" + "-"*70)
    old_password = input("Enter current password: ").strip()
    new_password = input("Enter new password: ").strip()
    confirm_password = input("Confirm new password: ").strip()
    
    if new_password != confirm_password:
        print("New passwords do not match.")
        return
    
    if users.change_password(email_id, old_password, new_password):
        print("Password changed successfully.")
    else:
        print("Current password is incorrect.")

def _get_average_from_marks(marks_str):
    """Helper to calculate average from comma-separated marks"""
    if not marks_str:
        return 0
    try:
        marks = [int(m.strip()) for m in marks_str.split(',')]
        return sum(marks) / len(marks) if marks else 0
    except:
        return 0

if __name__ == "__main__":
    main()
    