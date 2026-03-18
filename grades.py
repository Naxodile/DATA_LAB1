"""
Grades Overview:
Variables:
    email_id
    course_id
    marks (comma-separated integers 0-100)
    grade (letter grade: A, B, C, D, F)

Functions:
    add_new_mark(email_id, course_id, mark)
    delete_grade(email_id, course_id)
    modify_marks(email_id, course_id, marks_str)
    get_grades_by_student(email_id)
    get_grades_by_course(course_id)
    calculate_average(course_id)
    calculate_median(course_id)
    search_grades(search_term)
"""

import csvManager
import time

FIELDNAMES = ['email_id', 'course_id', 'marks', 'grades']

class Grades:
    def __init__(self, csv_manager=None):
        self.csv_manager = csvManager.csvManager('grades')
        self.grades = self.csv_manager.read_csv()
    
    def calculate_grade_from_marks(self, marks_str):
        if not marks_str or not isinstance(marks_str, str):
            return None
        
        try:
            marks_list = [int(m.strip()) for m in marks_str.split(',')]
            
            # Validate all marks are in range 0-100
            if not marks_list:
                return None
            
            for mark in marks_list:
                if mark < 0 or mark > 100:
                    return None
            
            average = sum(marks_list) / len(marks_list)
            
            if average >= 90:
                return 'A'
            elif average >= 80:
                return 'B'
            elif average >= 70:
                return 'C'
            elif average >= 60:
                return 'D'
            else:
                return 'F'
        
        except (ValueError, AttributeError, TypeError):
            return None
    
    def add_new_mark(self, email_id, course_id, mark):
        email_id = email_id.strip()
        course_id = course_id.strip()
        
        # Validate mark
        try:
            mark_int = int(mark)
            if mark_int < 0 or mark_int > 100:
                return False
        except (ValueError, TypeError):
            return False
        
        # Find existing record
        for grade in self.grades:
            if grade['email_id'] == email_id and grade['course_id'] == course_id:
                # Append to existing marks
                existing_marks = grade['marks']
                new_marks = f"{existing_marks},{mark_int}"
                letter_grade = self.calculate_grade_from_marks(new_marks)
                if letter_grade is None:
                    return False
                grade['marks'] = new_marks
                grade['grades'] = letter_grade
                self.csv_manager.write_csv(self.grades, fieldnames=FIELDNAMES)
                return True
        
        # Create initial record if doesn't exist
        new_grade = {
            'email_id': email_id,
            'course_id': course_id,
            'marks': str(mark_int),
            'grades': self.calculate_grade_from_marks(str(mark_int))
        }
        
        self.grades.append(new_grade)
        self.csv_manager.write_csv(self.grades, fieldnames=FIELDNAMES)
        return True
    
    def delete_grade(self, email_id, course_id):
        """Delete a grade record by email and course"""
        email_id = email_id.strip()
        course_id = course_id.strip()
        
        original_count = len(self.grades)
        self.grades = [grade for grade in self.grades 
                      if not (grade['email_id'] == email_id and grade['course_id'] == course_id)]
        
        if len(self.grades) < original_count:
            self.csv_manager.write_csv(self.grades, fieldnames=FIELDNAMES)
            return True
        
        return False
    
    def modify_marks(self, email_id, course_id, marks_str):
        email_id = email_id.strip()
        course_id = course_id.strip()
        marks_str = marks_str.strip()
        
        # Validate new marks
        letter_grade = self.calculate_grade_from_marks(marks_str)
        if letter_grade is None:
            return False
        
        # Find and update existing record
        for grade in self.grades:
            if grade['email_id'] == email_id and grade['course_id'] == course_id:
                grade['marks'] = marks_str
                grade['grades'] = letter_grade
                self.csv_manager.write_csv(self.grades, fieldnames=FIELDNAMES)
                return True
        
        return False
    
    def get_grades_by_student(self, email_id):
        email_id = email_id.strip()
        results = []
        
        for grade in self.grades:
            if grade['email_id'] == email_id:
                results.append(grade)
        
        return results
    
    def get_grades_by_course(self, course_id):
        course_id = course_id.strip()
        results = []
        
        for grade in self.grades:
            if grade['course_id'] == course_id:
                results.append(grade)
        
        return results
    
    def calculate_average(self, course_id):
        """Calculate average marks for all students in a course"""
        course_id = course_id.strip()
        course_grades = self.get_grades_by_course(course_id)
        
        if not course_grades:
            return None
        
        # Calculate average from each student's marks
        student_averages = []
        for grade in course_grades:
            marks_str = grade.get('marks', '')
            if marks_str:
                try:
                    marks = [int(m.strip()) for m in marks_str.split(',')]
                    if marks:
                        student_averages.append(sum(marks) / len(marks))
                except (ValueError, TypeError):
                    pass
        
        return sum(student_averages) / len(student_averages) if student_averages else None
    
    def calculate_median(self, course_id):
        """Calculate median marks for all students in a course"""
        course_id = course_id.strip()
        course_grades = self.get_grades_by_course(course_id)
        
        if not course_grades:
            return None
        
        # Calculate average from each student's marks
        student_averages = []
        for grade in course_grades:
            marks_str = grade.get('marks', '')
            if marks_str:
                try:
                    marks = [int(m.strip()) for m in marks_str.split(',')]
                    if marks:
                        student_averages.append(sum(marks) / len(marks))
                except (ValueError, TypeError):
                    pass
        
        if not student_averages:
            return None
        
        student_averages.sort()
        n = len(student_averages)
        
        if n % 2 == 0:
            return (student_averages[n//2 - 1] + student_averages[n//2]) / 2
        else:
            return student_averages[n//2]
    

    
    def search_grades(self, search_term):
        """Search grades by email or course"""
        results = []
        start_time = time.time()
        
        search_lower = search_term.lower().strip()
        
        for grade in self.grades:
            email_lower = grade.get('email_id', '').lower()
            course_lower = grade.get('course_id', '').lower()
            
            if search_lower in email_lower or search_lower in course_lower:
                results.append(grade)
        
        elapsed_time = time.time() - start_time
        return results, elapsed_time