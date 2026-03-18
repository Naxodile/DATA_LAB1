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
import time

FIELDNAMES = ['course_id', 'course_name', 'credits']

class Courses:
    def __init__(self):
        self.csv_manager = csvManager.csvManager('courses')
        self.courses = self.csv_manager.read_csv()
    
    def display_courses(self):
        if not self.courses:
            print("No courses available.")
            return
        
        print("\n" + "="*70)
        print(f"{'Course ID':<15} {'Course Name':<30} {'Credits':<15}")
        print("="*70)
        
        for course in self.courses:
            print(f"{course.get('course_id', 'N/A'):<15} {course.get('course_name', 'N/A'):<30} {course.get('credits', 'N/A'):<15}")
        
        print("="*70)
        return self.courses
    
    def add_new_course(self, course_data):
        # Courses must have unique course_id
        if self.get_course_by_id(course_data['course_id']):
            print(f"Course with ID {course_data['course_id']} already exists.")
            return False
        self.courses.append(course_data)
        self.csv_manager.write_csv(self.courses, fieldnames=FIELDNAMES)
        return True
    
    def delete_new_course(self, course_id):
        original_count = len(self.courses)
        self.courses = [course for course in self.courses if course['course_id'] != course_id]
        if len(self.courses) < original_count:
            self.csv_manager.write_csv(self.courses, fieldnames=FIELDNAMES)
            return True
        return False
    
    def modify_course_details(self, course_id, updated_data):
        for course in self.courses:
            if course['course_id'] == course_id:
                # Update only the fields provided in updated_data
                if 'course_name' in updated_data:
                    course['course_name'] = updated_data['course_name']
                if 'credits' in updated_data:
                    course['credits'] = updated_data['credits']
                self.csv_manager.write_csv(self.courses, fieldnames=FIELDNAMES)
                return True
        return False
    
    def get_course_by_id(self, course_id):
        for course in self.courses:
            if course['course_id'] == course_id:
                return course
        return None
    
    def search_courses(self, search_term):
        results = []
        start_time = time.time()
        
        search_lower = search_term.lower()
        for course in self.courses:
            if (search_lower in course.get('course_id').lower() or
                search_lower in course.get('course_name').lower()):
                results.append(course)
        
        elapsed_time = time.time() - start_time
        return results, elapsed_time