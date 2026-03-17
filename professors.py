"""
Professors overview:
Variables:
    FirstName
    LastName
    email_address
    Courses.id
Functions:
    display_records()
    add_new_professor()
    delete_new_professor(email_id)
    modify_professor_details(email_id, updated_data)
    show_course_details_by_professor(email_id, courses)
"""
import csvManager

FIELDNAMES = ['email_id', 'first_name', 'last_name', 'courses']

class Professors:
    def __init__(self):
        self.csv_manager = csvManager.csvManager('professors')
        self.professors = self.csv_manager.read_csv()
    
    def display_records(self):
        return self.professors
    
    def add_new_professor(self, professor_data):
        self.professors.append(professor_data)
        self.csv_manager.write_csv(self.professors, fieldnames=FIELDNAMES)
    
    def delete_new_professor(self, email_id):
        self.professors = [professor for professor in self.professors if professor['email_address'] != email_id]
        self.csv_manager.write_csv(self.professors, fieldnames=FIELDNAMES)
    
    def modify_professor_details(self, email_id, updated_data):
        for professor in self.professors:
            if professor['email_address'] == email_id:
                professor.update(updated_data)
                self.csv_manager.write_csv(self.professors, fieldnames=FIELDNAMES)
                return True
        return False

    def show_course_details_by_professor(self, email_id, courses):
        for professor in self.professors:
            if professor['email_address'] == email_id:
                professor_courses = professor.get('courses', [])
                course_details = []
                for course_id in professor_courses:
                    for course in courses:
                        if course['course_id'] == course_id:
                            course_details.append(course)
                return course_details
        return None