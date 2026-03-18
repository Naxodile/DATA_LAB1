import unittest
from students import Students
from courses import Courses
from professors import Professors
from grades import Grades
from loginUser import Users
import time

class TestStudents(unittest.TestCase):
    """Test student-related functionality"""
    
    def setUp(self):
        self.students = Students()
        self.test_id = "test_1"
    
    def test_add_student(self):
        student_data = {
            'email_id': f'test_{self.test_id}@example.com',
            'first_name': 'John',
            'last_name': 'Doe',
            'courses': 'DATA201,DATA200'
        }
        result = self.students.add_new_student(student_data)
        self.assertTrue(result)
    
    def test_delete_student(self):
        # First add a student
        student_data = {
            'email_id': f'delete_test_{self.test_id}@example.com',
            'first_name': 'Jane',
            'last_name': 'Smith',
            'courses': 'DATA201'
        }
        self.students.add_new_student(student_data)
        
        # Then delete
        result = self.students.delete_new_student(f'delete_test_{self.test_id}@example.com')
        self.assertTrue(result)
    
    def test_search_student(self):
        """Test searching for students"""
        student_data = {
            'email_id': f'search_{self.test_id}@example.com',
            'first_name': 'Bob',
            'last_name': 'Johnson',
            'courses': 'DATA200'
        }
        self.students.add_new_student(student_data)
        
        # Search for the student
        results, elapsed_time = self.students.search_student(f'search_{self.test_id}')
        self.assertTrue(len(results) >= 1)  # At least one result
        self.assertTrue(elapsed_time >= 0)
    
    def test_sort_students(self):
        """Test sorting students"""
        # Add multiple students with unique IDs
        students_data = [
            {'email_id': f'sort1_{self.test_id}@example.com', 'first_name': 'Alice', 'last_name': 'Alpha', 'courses': 'DATA201'},
            {'email_id': f'sort2_{self.test_id}@example.com', 'first_name': 'Bob', 'last_name': 'Beta', 'courses': 'DATA201'},
        ]
        
        for student in students_data:
            self.students.add_new_student(student)
        
        # Sort by first_name instead of marks
        sorted_students, elapsed_time = self.students.sort_students('first_name', reverse=True)
        self.assertTrue(elapsed_time >= 0)
        self.assertTrue(len(sorted_students) > 0)

class TestCourses(unittest.TestCase):
    """Test course-related functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.courses = Courses()
        self.test_id = "test_1"
    
    def test_add_course(self):
        """Test adding a new course"""
        course_data = {
            'course_id': f'CS{self.test_id}',
            'course_name': 'Intro to Computer Science',
            'credits': '3'
        }
        result = self.courses.add_new_course(course_data)
        self.assertTrue(result)
    
    def test_delete_course(self):
        """Test deleting a course"""
        # First add a course
        course_data = {
            'course_id': f'DEL{self.test_id}',
            'course_name': 'Course to Delete',
            'credits': '3'
        }
        self.courses.add_new_course(course_data)
        
        # Then delete
        result = self.courses.delete_new_course(f'DEL{self.test_id}')
        self.assertTrue(result)
    
    def test_modify_course(self):
        """Test modifying a course"""
        # First add a course
        course_data = {
            'course_id': f'MOD{self.test_id}',
            'course_name': 'Original Course Name',
            'credits': '3'
        }
        self.courses.add_new_course(course_data)
        
        # Modify it
        updated_data = {
            'course_name': 'Modified Course Name',
            'credits': '4'
        }
        result = self.courses.modify_course_details(f'MOD{self.test_id}', updated_data)
        self.assertTrue(result)
    
    def test_search_courses(self):
        """Test searching for courses"""
        # Add a course
        course_data = {
            'course_id': f'SRC{self.test_id}',
            'course_name': 'Searchable Course',
            'credits': '4'
        }
        self.courses.add_new_course(course_data)
        
        # Search for the course
        results, elapsed_time = self.courses.search_courses(f'SRC{self.test_id}')
        self.assertTrue(len(results) >= 1)
        self.assertTrue(elapsed_time >= 0)

class TestGrades(unittest.TestCase):
    """Test grade-related functionality"""
    
    def setUp(self):
        self.grades = Grades()
        self.test_id = "test_1"
    
    def test_add_mark(self):
        """Test adding a single mark (creates initial record)"""
        result = self.grades.add_new_mark(
            f'student_{self.test_id}@example.com',
            f'CS{self.test_id}',
            95
        )
        self.assertTrue(result)
    
    def test_modify_marks(self):
        """Test modifying all marks for a student"""
        # First add a mark
        self.grades.add_new_mark(
            f'modify_{self.test_id}@example.com',
            f'CS{self.test_id}',
            85
        )
        
        # Modify all marks with a comma-separated string
        result = self.grades.modify_marks(
            f'modify_{self.test_id}@example.com',
            f'CS{self.test_id}',
            '92,88,95'
        )
        self.assertTrue(result)
    
    def test_delete_grade(self):
        """Test deleting a grade"""
        # First add a mark
        self.grades.add_new_mark(
            f'delgrade_{self.test_id}@example.com',
            f'CS{self.test_id}',
            75
        )
        
        # Delete it
        result = self.grades.delete_grade(
            f'delgrade_{self.test_id}@example.com',
            f'CS{self.test_id}'
        )
        self.assertTrue(result)
    
    def test_calculate_average(self):
        """Test calculating average mark for a course"""
        course_id = f'TST{self.test_id}'
        # Add marks for multiple students in the same course
        self.grades.add_new_mark(f'stu1_{self.test_id}@example.com', course_id, 90)
        self.grades.add_new_mark(f'stu2_{self.test_id}@example.com', course_id, 80)
        self.grades.add_new_mark(f'stu3_{self.test_id}@example.com', course_id, 100)
        
        # Calculate average
        average = self.grades.calculate_average(course_id)
        self.assertIsNotNone(average)
        self.assertTrue(average == 90.0)
    
    def test_calculate_median(self):
        """Test calculating median mark for a course"""
        course_id = f'MED{self.test_id}'
        # Add marks for multiple students
        self.grades.add_new_mark(f'med1_{self.test_id}@example.com', course_id, 90)
        self.grades.add_new_mark(f'med2_{self.test_id}@example.com', course_id, 80)
        
        median = self.grades.calculate_median(course_id)
        self.assertTrue(median is None or isinstance(median, (int, float)))

class TestProfessors(unittest.TestCase):
    """Test professor-related functionality"""
    
    def setUp(self):
        self.professors = Professors()
        self.test_id = "test_1"
    
    def test_add_professor(self):
        """Test adding a new professor"""
        professor_data = {
            'email_id': f'prof_{self.test_id}@example.com',
            'first_name': 'Dr.',
            'last_name': 'Smith',
            'courses': 'DATA201,DATA202'
        }
        result = self.professors.add_new_professor(professor_data)
        self.assertTrue(result)
    
    def test_delete_professor(self):
        """Test deleting a professor"""
        # First add a professor
        professor_data = {
            'email_id': f'del_prof_{self.test_id}@example.com',
            'first_name': 'Dr.',
            'last_name': 'Jones',
            'courses': 'DATA200'
        }
        self.professors.add_new_professor(professor_data)
        
        # Then delete
        result = self.professors.delete_new_professor(f'del_prof_{self.test_id}@example.com')
        self.assertTrue(result)
    
    def test_modify_professor(self):
        """Test modifying a professor"""
        # First add a professor
        professor_data = {
            'email_id': f'mod_prof_{self.test_id}@example.com',
            'first_name': 'Dr.',
            'last_name': 'Brown',
            'courses': 'DATA201'
        }
        self.professors.add_new_professor(professor_data)
        
        # Modify the professor
        updated_data = {
            'first_name': 'Prof.',
            'courses': 'DATA201,DATA202,DATA203'
        }
        result = self.professors.modify_professor_details(f'mod_prof_{self.test_id}@example.com', updated_data)
        self.assertTrue(result)

class TestLogin(unittest.TestCase):
    """Test login functionality"""
    
    def setUp(self):
        self.users = Users()
        self.test_id = "test_1"
    
    def test_add_user(self):
        """Test adding a new user"""
        result = self.users.add_new_user(f'usr{self.test_id}@example.com', 'password123', 'student')
        self.assertTrue(result)
    
    def test_email_exists(self):
        """Test checking if email exists"""
        email = f'exist_{self.test_id}@example.com'
        self.users.add_new_user(email, 'pass123', 'student')
        self.assertTrue(self.users.email_exists(email))
    
    def test_login(self):
        """Test user login"""
        email = f'login_{self.test_id}@example.com'
        self.users.add_new_user(email, 'testpass123', 'professor')
        result = self.users.login(email, 'testpass123')
        self.assertTrue(result)
    
    def test_change_password(self):
        """Test password change"""
        email = f'changepwd_{self.test_id}@example.com'
        self.users.add_new_user(email, 'oldpass123', 'student')
        result = self.users.change_password(email, 'oldpass123', 'newpass123')
        self.assertTrue(result)

class TestPerformance(unittest.TestCase):
    """Test performance metrics and large-scale operations"""
    
    def setUp(self):
        self.students = Students()
        self.grades = Grades()
    
    def test_load_and_search_large_dataset(self):
        """Test loading existing CSV data and performing searches with timing"""
        
        all_students = self.students.students
        total_records = len(all_students)
        
        print(f"\nTotal student records loaded from CSV: {total_records}")
        
        # Perform multiple searches and measure timing
        search_terms = ['student', 'data', 'john', 'email']
        total_search_time = 0
        
        for term in search_terms:
            results, elapsed_time = self.students.search_student(term)
            total_search_time += elapsed_time
            print(f"Search for '{term}': {len(results)} results in {elapsed_time:.6f} seconds")
        
        print(f"\nTotal search time across all queries: {total_search_time:.6f} seconds")
        self.assertTrue(total_search_time < 2.0)
    
    def test_student_records_bulk_load(self):
        """Test adding/deleting/modifying 1000 student records"""
        
        import time
        start_time = time.time()
        
        # Add 1000 student records
        num_records = 1000
        print(f"\nAdding {num_records} student records...")
        
        for i in range(num_records):
            student_data = {
                'email_id': f'bulk_student_{i:04d}@example.com',
                'first_name': f'Student{i}',
                'last_name': f'Test{i % 100}',
                'courses': f'DATA{200 + (i % 3)}'
            }
            result = self.students.add_new_student(student_data)
            # Results should be True for successful adds, False for duplicates
        
        add_time = time.time() - start_time
        print(f"Time to add {num_records} records: {add_time:.2f} seconds")
        
        # Verify records were added
        all_students = self.students.students
        print(f"Total student records in system: {len(all_students)}")
        self.assertTrue(len(all_students) >= num_records)

        # Test modification
        modify_start = time.time()
        for i in range(100):
            updated_data = {
                'first_name': f'Modified_{i}',
                'last_name': f'Updated_{i}'
            }
            self.students.update_student_record(f'bulk_student_{i*10:04d}@example.com', updated_data)
        modify_time = time.time() - modify_start
        
        print(f"Modified 10 records in {modify_time:.2f} seconds")

        # Test deletion
        delete_start = time.time()
        delete_count = 0
        for i in range(num_records):
            result = self.students.delete_new_student(f'bulk_student_{i:04d}@example.com')
            if result:
                delete_count += 1
        delete_time = time.time() - delete_start
        
        print(f"Deleted {delete_count} records in {delete_time:.2f} seconds")

    
    def test_sort_by_email_ascending_descending(self):
        """Test sorting students by email in ascending and descending order with timing"""
        
        import time
        
        # Sort ascending by email
        start_time = time.time()
        sorted_asc, elapsed_asc = self.students.sort_students('email_id', reverse=False)
        print(f"\nSort by email (ascending): {len(sorted_asc)} records in {elapsed_asc:.6f} seconds")
        
        # Sort descending by email
        start_time = time.time()
        sorted_desc, elapsed_desc = self.students.sort_students('email_id', reverse=True)
        print(f"Sort by email (descending): {len(sorted_desc)} records in {elapsed_desc:.6f} seconds")
        
        self.assertTrue(elapsed_asc < 1.0)
        self.assertTrue(elapsed_desc < 1.0)
        self.assertEqual(len(sorted_asc), len(sorted_desc))
    
    def test_sort_by_marks_with_grades(self):
        """Test sorting students by marks (derived from grades) with timing"""

        import time
        
        # Add multiple grades for sorting
        course_id = 'SORT_DATA200'
        for i in range(50):
            email = f'sort_mark_student_{i:03d}@example.com'
            # Add student first
            student_data = {
                'email_id': email,
                'first_name': f'Student{i}',
                'last_name': f'Sort{i}',
                'courses': course_id
            }
            self.students.add_new_student(student_data)
            
            # Add marks (varying scores for sorting)
            mark = 60 + (i % 40)  # Marks from 60-99
            self.grades.add_new_mark(email, course_id, mark)
        
        # Get grades for course and display with timing
        grades_start = time.time()
        course_grades = self.grades.get_grades_by_course(course_id)
        grades_time = time.time() - grades_start
        
        print(f"\nRetrieved {len(course_grades)} grade records in {grades_time:.6f} seconds")
        
        # Sort by calculated average (ascending)
        sort_start = time.time()
        sorted_by_average_asc = sorted(course_grades, 
                                       key=lambda x: self._get_average_from_marks(x['marks']),
                                       reverse=False)
        sort_time_asc = time.time() - sort_start
        
        print(f"Sort by average marks (ascending): {sort_time_asc:.6f} seconds")
        
        # Sort by calculated average (descending)
        sort_start = time.time()
        sorted_by_average_desc = sorted(course_grades,
                                        key=lambda x: self._get_average_from_marks(x['marks']),
                                        reverse=True)
        sort_time_desc = time.time() - sort_start
        
        print(f"Sort by average marks (descending): {sort_time_desc:.6f} seconds")
        
        self.assertEqual(len(sorted_by_average_asc), len(course_grades))
        self.assertTrue(sort_time_asc < 0.5)
        self.assertTrue(sort_time_desc < 0.5)
    
    def _get_average_from_marks(self, marks_str):
        """Helper to calculate average from comma-separated marks"""
        if not marks_str:
            return 0
        try:
            marks = [int(m.strip()) for m in marks_str.split(',')]
            return sum(marks) / len(marks) if marks else 0
        except:
            return 0
    
    def test_search_performance(self):
        """Test search performance with timing"""
        results, elapsed_time = self.students.search_student('student')
        print(f"\nSearch time for students: {elapsed_time:.6f} seconds")
        self.assertTrue(elapsed_time < 1.0)
    
    def test_sort_performance(self):
        """Test sort performance with timing"""
        sorted_students, elapsed_time = self.students.sort_students('email_id')
        print(f"Sort time for students: {elapsed_time:.6f} seconds")
        self.assertTrue(elapsed_time < 1.0)


if __name__ == '__main__':
    unittest.main(verbosity=2)

