"""
Courses overview:
Variables:
    Course_id
    Credits
    Course_name
Functions:
    display_courses()
    add_new_course()
    delete_new_course()
"""
import csvManager

FIELDNAMES = ['course_id', 'course_name', 'credits']

class Courses:
    def __init__(self):
        self.csv_manager = csvManager.csvManager('courses')
        self.courses = self.csv_manager.read_csv()
    
    def display_courses(self):
        return self.courses
    
    def add_new_course(self, course_data):
        self.courses.append(course_data)
        self.csv_manager.write_csv(self.courses, fieldnames=FIELDNAMES)
    
    def delete_new_course(self, course_id):
        self.courses = [course for course in self.courses if course['course_id'] != course_id]
        self.csv_manager.write_csv(self.courses, fieldnames=FIELDNAMES)