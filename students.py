"""
Students Overview:
Variables (each student record):
    FirstName
    LastName
    email_address
    Courses.id
    Marks (list of mark objects)
Functions:
    display_records(email_id)
    add_new_student()
    delete_new_student(email_id)
    check_my_grades(email_id)
    update_student_record(email_id)
    check_my_marks(email_id)
    """
import csvManager

FIELDNAMES = ['email_id', 'first_name', 'last_name', 'courses', 'grades', 'marks']

class Students:
    def __init__(self, csv_manager):
        self.csv_manager = csvManager.csvManager('students')
        self.students = self.csv_manager.read_csv()
    
    def display_records(self):
        return self.students
    
    def add_new_student(self, student_data):
        self.students.append(student_data)
        self.csv_manager.write_csv(self.students, fieldnames=FIELDNAMES)
    
    def delete_new_student(self, email_id):
        self.students = [student for student in self.students if student['email_address'] != email_id]
        self.csv_manager.write_csv(self.students, fieldnames=FIELDNAMES)
    
    def check_my_grades(self, email_id):
        for student in self.students:
            if student['email_address'] == email_id:
                return student['grades']
        return None

    def update_student_record(self, email_id, updated_data):
        for student in self.students:
            if student['email_address'] == email_id:
                student.update(updated_data)
                self.csv_manager.write_csv(self.students, fieldnames=FIELDNAMES)
                return True
        return False

    def check_my_marks(self, email_id):
        for student in self.students:
            if student['email_address'] == email_id:
                return student['marks']
        return None