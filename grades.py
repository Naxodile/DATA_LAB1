"""
Grades Overview:
Variables:
    email_address
    course_id
    Grade
    Marks
Functions:
    display_records()
    add_new_grade()
    delete_grade(email_id, course_id)
    modify_grade(email_id, course_id, updated_data)
"""

import csvManager

FIELDNAMES = ['email_id', 'course_id', 'grades', 'marks']

class Grades:
    def __init__(self, csv_manager):
        self.csv_manager = csvManager.csvManager('grades')
        self.grades = self.csv_manager.read_csv()
    
    def display_records(self):
        return self.grades
    
    def add_new_grade(self, grade_data):
        self.grades.append(grade_data)
        self.csv_manager.write_csv(self.grades, fieldnames=FIELDNAMES)
    
    def delete_grade(self, email_id, course_id):
        self.grades = [grade for grade in self.grades if not (grade['email_id'] == email_id and grade['course_id'] == course_id)]
        self.csv_manager.write_csv(self.grades, fieldnames=FIELDNAMES)
    
    def modify_grade(self, email_id, course_id, updated_data):
        for grade in self.grades:
            if grade['email_id'] == email_id and grade['course_id'] == course_id:
                grade.update(updated_data)
                self.csv_manager.write_csv(self.grades, fieldnames=FIELDNAMES)
                return True
        return False