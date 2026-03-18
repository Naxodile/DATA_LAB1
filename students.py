"""
Students Overview:
Variables (each student record):
    FirstName
    LastName
    email_address
    Courses.id
Functions:
    add_new_student()
    delete_new_student(email_id)
    update_student_record(email_id)
    get_students_by_course()
    search_student()
    sort_students()
    
Note: Grades and marks are stored separately in grades.csv
      and are looked up via course_id and email_id
    """
import csvManager
import time

FIELDNAMES = ['email_id', 'first_name', 'last_name', 'courses']

class Students:
    def __init__(self, csv_manager=None):
        self.csv_manager = csvManager.csvManager('students')
        self.students = self.csv_manager.read_csv()
    
    def add_new_student(self, student_data):
        self.students.append(student_data)
        self.csv_manager.write_csv(self.students, fieldnames=FIELDNAMES)
        return True
    
    def delete_new_student(self, email_id):
        original_count = len(self.students)
        self.students = [student for student in self.students if student['email_id'] != email_id]
        if len(self.students) < original_count:
            self.csv_manager.write_csv(self.students, fieldnames=FIELDNAMES)
            return True
        return False
    
    def update_student_record(self, email_id, updated_data):
        for student in self.students:
            if student['email_id'] == email_id:
                student.update(updated_data)
                self.csv_manager.write_csv(self.students, fieldnames=FIELDNAMES)
                return True
        return False
    
    def get_student_by_email(self, email_id):
        for student in self.students:
            if student['email_id'] == email_id:
                return student
        return None
    
    def get_students_by_course(self, course_id):
        return [student for student in self.students if course_id in student.get('courses', '').split(',')]
    
    def search_student(self, search_term):
        search_lower = search_term.lower()
        results = []
        start_time = time.time()
        
        for student in self.students:
            if (search_lower in student.get('email_id', '').lower() or
                search_lower in student.get('first_name', '').lower() or
                search_lower in student.get('last_name', '').lower()):
                results.append(student)
        
        elapsed_time = time.time() - start_time
        return results, elapsed_time
    
    def sort_students(self, sort_by='first_name', reverse=False):
        start_time = time.time()
        
        # Sort by the specified field from student record
        sorted_students = sorted(self.students, 
                               key=lambda x: x.get(sort_by, '').lower(), 
                               reverse=reverse)
        
        elapsed_time = time.time() - start_time
        return sorted_students, elapsed_time