"""
Professors overview:
Variables:
    FirstName
    LastName
    email_address
    Courses.id
Functions:
    add_new_professor()
    delete_new_professor(email_id)
    modify_professor_details(email_id, updated_data)
    show_course_details_by_professor(email_id, courses)
"""
import csvManager
import time

FIELDNAMES = ['email_id', 'first_name', 'last_name', 'courses']

class Professors:
    def __init__(self):
        self.csv_manager = csvManager.csvManager('professors')
        self.professors = self.csv_manager.read_csv()
    
    def add_new_professor(self, professor_data):
        self.professors.append(professor_data)
        self.csv_manager.write_csv(self.professors, fieldnames=FIELDNAMES)
        return True
    
    def delete_new_professor(self, email_id):
        original_count = len(self.professors)
        self.professors = [professor for professor in self.professors if professor['email_id'] != email_id]
        if len(self.professors) < original_count:
            self.csv_manager.write_csv(self.professors, fieldnames=FIELDNAMES)
            return True
        return False
    
    def modify_professor_details(self, email_id, updated_data):
        for professor in self.professors:
            if professor['email_id'] == email_id:
                professor.update(updated_data)
                self.csv_manager.write_csv(self.professors, fieldnames=FIELDNAMES)
                return True
        return False

    def get_professor_by_email(self, email_id):
        for professor in self.professors:
            if professor['email_id'] == email_id:
                return professor
        return None

    def show_course_details_by_professor(self, email_id, courses):
        # Get courses taught by a professor
        for professor in self.professors:
            if professor['email_id'] == email_id:
                professor_courses = professor.get('courses', '')
                course_ids = [c.strip() for c in professor_courses.split(',') if c.strip()]
                course_details = []
                for course_id in course_ids:
                    for course in courses:
                        if course.get('course_id') == course_id:
                            course_details.append(course)
                return course_details
        return None
    
    def search_professors(self, search_term):
        results = []
        start_time = time.time()
        
        search_lower = search_term.lower()
        for prof in self.professors:
            if (search_lower in prof.get('first_name', '').lower() or
                search_lower in prof.get('last_name', '').lower()):
                results.append(prof)
        
        elapsed_time = time.time() - start_time
        return results, elapsed_time