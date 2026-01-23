import sqlite3
from datetime import datetime
import random

class Database:
    def __init__(self, db_name='student_management.db'):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        
    def connect(self):
        """Establish database connection"""
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
        
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            
    def create_tables(self):
        """Create all required tables"""
        self.connect()
        
        # Users Table (for authentication)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                full_name TEXT NOT NULL,
                email TEXT,
                phone TEXT,
                role TEXT NOT NULL,
                is_active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Students Table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                father_name TEXT NOT NULL,
                mother_name TEXT NOT NULL,
                aadhaar_number TEXT UNIQUE NOT NULL,
                class_room TEXT NOT NULL,
                bus_number TEXT NOT NULL,
                route_number TEXT NOT NULL,
                specialization TEXT NOT NULL,
                user_id INTEGER,
                parent_user_id INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id),
                FOREIGN KEY (parent_user_id) REFERENCES users(user_id)
            )
        ''')
        
        # Marks Table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS marks (
                mark_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                subject TEXT NOT NULL,
                test_day TEXT NOT NULL,
                marks INTEGER NOT NULL,
                max_marks INTEGER DEFAULT 100,
                uploaded_by TEXT DEFAULT 'Teacher',
                uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
            )
        ''')
        
        # Teachers Table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS teachers (
                teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                employee_id TEXT UNIQUE NOT NULL,
                subjects TEXT,
                qualification TEXT,
                experience_years INTEGER,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
            )
        ''')
        
        # Bus Drivers Table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS bus_drivers (
                driver_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                employee_id TEXT UNIQUE NOT NULL,
                license_number TEXT UNIQUE NOT NULL,
                bus_number TEXT NOT NULL,
                route_number TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
            )
        ''')
        
        # Principal Table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS principals (
                principal_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                employee_id TEXT UNIQUE NOT NULL,
                qualification TEXT,
                experience_years INTEGER,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
            )
        ''')
        
        # Create indexes for faster queries
        self.cursor.execute('CREATE INDEX IF NOT EXISTS idx_student_name ON students(student_name)')
        self.cursor.execute('CREATE INDEX IF NOT EXISTS idx_aadhaar ON students(aadhaar_number)')
        self.cursor.execute('CREATE INDEX IF NOT EXISTS idx_marks_student ON marks(student_id)')
        self.cursor.execute('CREATE INDEX IF NOT EXISTS idx_username ON users(username)')
        self.cursor.execute('CREATE INDEX IF NOT EXISTS idx_user_role ON users(role)')
        
        self.conn.commit()
        self.close()
        print("✅ Database tables created successfully!")
        
    def generate_sample_data(self, num_students=100):
        """Generate sample student data"""
        self.connect()
        
        # Sample data
        first_names = [
            'Rahul', 'Priya', 'Amit', 'Sneha', 'Vikas', 'Anjali', 'Rohit', 'Neha',
            'Sanjay', 'Pooja', 'Arjun', 'Kavya', 'Vikram', 'Riya', 'Karan', 'Simran',
            'Aditya', 'Divya', 'Rajesh', 'Meera', 'Suresh', 'Anita', 'Deepak', 'Preeti',
            'Manoj', 'Sunita', 'Ashok', 'Rekha', 'Ramesh', 'Geeta', 'Mohan', 'Shweta',
            'Prakash', 'Nisha', 'Ajay', 'Usha', 'Rajeev', 'Suman', 'Pankaj', 'Rani',
            'Naveen', 'Shilpa', 'Ravi', 'Madhuri', 'Sandeep', 'Seema', 'Mahesh', 'Kiran'
        ]
        
        last_names = [
            'Kumar', 'Sharma', 'Singh', 'Verma', 'Gupta', 'Reddy', 'Patel', 'Joshi',
            'Yadav', 'Mishra', 'Pandey', 'Rao', 'Nair', 'Mehta', 'Shah', 'Agarwal',
            'Choudhary', 'Saxena', 'Jain', 'Malhotra', 'Bhatia', 'Kapoor', 'Chopra'
        ]
        
        father_titles = ['Mr.', 'Shri']
        mother_titles = ['Mrs.', 'Smt.']
        
        classes = ['Class 6-A', 'Class 6-B', 'Class 7-A', 'Class 7-B', 
                   'Class 8-A', 'Class 8-B', 'Class 9-A', 'Class 9-B',
                   'Class 10-A', 'Class 10-B', 'Class 11-Science', 'Class 11-Commerce',
                   'Class 12-Science', 'Class 12-Commerce']
        
        specializations = ['Mathematics', 'Science', 'Commerce', 'Arts', 'Computer Science', 
                          'Biology', 'Physics', 'Chemistry', 'English', 'Hindi']
        
        routes = ['Route-1 (North)', 'Route-2 (South)', 'Route-3 (East)', 
                  'Route-4 (West)', 'Route-5 (Central)']
        
        subjects = ['Mathematics', 'Science', 'English', 'Hindi', 'Social Studies', 
                   'Computer Science', 'Physical Education']
        
        test_days = ['Sunday', 'Monday', 'Friday']
        
        print(f"🚀 Generating {num_students} students with marks...")
        
        for i in range(num_students):
            # Generate student details
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            student_name = f"{first_name} {last_name}"
            
            father_first = random.choice(first_names[:30])  # Male names
            father_name = f"{random.choice(father_titles)} {father_first} {last_name}"
            
            mother_first = random.choice(first_names[10:])  # Female names
            mother_name = f"{random.choice(mother_titles)} {mother_first} {last_name}"
            
            # Generate unique 12-digit Aadhaar
            aadhaar = f"{random.randint(100000000000, 999999999999)}"
            
            class_room = random.choice(classes)
            bus_number = f"BUS-{random.randint(1, 20):02d}"
            route_number = random.choice(routes)
            specialization = random.choice(specializations)
            
            # Insert student
            try:
                self.cursor.execute('''
                    INSERT INTO students 
                    (student_name, father_name, mother_name, aadhaar_number, 
                     class_room, bus_number, route_number, specialization)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (student_name, father_name, mother_name, aadhaar,
                      class_room, bus_number, route_number, specialization))
                
                student_id = self.cursor.lastrowid
                
                # Add marks for each subject and test day
                for subject in subjects:
                    for test_day in test_days:
                        marks = random.randint(35, 100)
                        self.cursor.execute('''
                            INSERT INTO marks 
                            (student_id, subject, test_day, marks)
                            VALUES (?, ?, ?, ?)
                        ''', (student_id, subject, test_day, marks))
                
                if (i + 1) % 20 == 0:
                    print(f"   ✓ Generated {i + 1} students...")
                    
            except sqlite3.IntegrityError:
                print(f"   ⚠ Skipped duplicate Aadhaar for student {i+1}")
                continue
        
        self.conn.commit()
        self.close()
        print(f"✅ Successfully generated {num_students} students with complete marks!")
        
    def create_default_users(self):
        """Create default users for all roles"""
        self.connect()
        
        print("🔐 Creating default users...")
        
        # Default users data
        users_data = [
            # Admin
            ('admin', 'admin123', 'System Administrator', 'admin@school.com', '9999999999', 'admin'),
            
            # Principal
            ('principal', 'principal123', 'Dr. Rajesh Kumar', 'principal@school.com', '9988776655', 'principal'),
            
            # Teachers
            ('teacher1', 'teacher123', 'Mr. Amit Sharma', 'amit.sharma@school.com', '9876543210', 'teacher'),
            ('teacher2', 'teacher123', 'Mrs. Priya Singh', 'priya.singh@school.com', '9876543211', 'teacher'),
            ('teacher3', 'teacher123', 'Mr. Vikram Patel', 'vikram.patel@school.com', '9876543212', 'teacher'),
            
            # Bus Drivers
            ('driver1', 'driver123', 'Mr. Ramesh Yadav', 'ramesh.yadav@school.com', '9765432109', 'bus_driver'),
            ('driver2', 'driver123', 'Mr. Suresh Kumar', 'suresh.kumar@school.com', '9765432108', 'bus_driver'),
            ('driver3', 'driver123', 'Mr. Mahesh Verma', 'mahesh.verma@school.com', '9765432107', 'bus_driver'),
        ]
        
        for username, password, full_name, email, phone, role in users_data:
            try:
                self.cursor.execute('''
                    INSERT INTO users (username, password, full_name, email, phone, role)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (username, password, full_name, email, phone, role))
                user_id = self.cursor.lastrowid
                
                # Add role-specific data
                if role == 'principal':
                    self.cursor.execute('''
                        INSERT INTO principals (user_id, employee_id, qualification, experience_years)
                        VALUES (?, ?, ?, ?)
                    ''', (user_id, 'EMP-PRIN-001', 'Ph.D. in Education', 25))
                    
                elif role == 'teacher':
                    emp_num = int(username[-1]) if username[-1].isdigit() else 1
                    subjects = ['Mathematics, Science', 'English, Hindi', 'Social Studies, Computer Science'][emp_num - 1]
                    self.cursor.execute('''
                        INSERT INTO teachers (user_id, employee_id, subjects, qualification, experience_years)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (user_id, f'EMP-TCH-{emp_num:03d}', subjects, 'M.Ed.', random.randint(5, 15)))
                    
                elif role == 'bus_driver':
                    driver_num = int(username[-1]) if username[-1].isdigit() else 1
                    bus_num = f'BUS-{driver_num:02d}'
                    routes = ['Route-1 (North)', 'Route-2 (South)', 'Route-3 (East)']
                    route = routes[driver_num - 1] if driver_num <= 3 else 'Route-4 (West)'
                    
                    self.cursor.execute('''
                        INSERT INTO bus_drivers (user_id, employee_id, license_number, bus_number, route_number)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (user_id, f'EMP-DRV-{driver_num:03d}', f'DL-{random.randint(100000, 999999)}', 
                          bus_num, route))
                
                print(f"   ✓ Created {role}: {username}")
                
            except sqlite3.IntegrityError:
                print(f"   ⚠ User {username} already exists")
        
        # Create parent and student users for first 10 students
        self.cursor.execute('SELECT student_id, student_name, father_name FROM students LIMIT 10')
        students = self.cursor.fetchall()
        
        for student_id, student_name, father_name in students:
            # Create parent user
            parent_username = f"parent{student_id}"
            parent_password = f"parent{student_id}123"
            
            try:
                self.cursor.execute('''
                    INSERT INTO users (username, password, full_name, email, phone, role)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (parent_username, parent_password, father_name, 
                      f"parent{student_id}@school.com", f"98765{student_id:05d}", 'parent'))
                parent_user_id = self.cursor.lastrowid
                
                # Create student user
                student_username = f"student{student_id}"
                student_password = f"student{student_id}123"
                
                self.cursor.execute('''
                    INSERT INTO users (username, password, full_name, email, phone, role)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (student_username, student_password, student_name,
                      f"student{student_id}@school.com", f"97654{student_id:05d}", 'student'))
                student_user_id = self.cursor.lastrowid
                
                # Link users to student record
                self.cursor.execute('''
                    UPDATE students 
                    SET user_id = ?, parent_user_id = ?
                    WHERE student_id = ?
                ''', (student_user_id, parent_user_id, student_id))
                
            except sqlite3.IntegrityError:
                continue
        
        self.conn.commit()
        self.close()
        print("✅ Default users created successfully!")
        
    def authenticate_user(self, username, password):
        """Authenticate user and return user details"""
        self.connect()
        self.cursor.execute('''
            SELECT user_id, username, full_name, email, phone, role, is_active
            FROM users
            WHERE username = ? AND password = ? AND is_active = 1
        ''', (username, password))
        user = self.cursor.fetchone()
        self.close()
        
        if user:
            return {
                'user_id': user[0],
                'username': user[1],
                'full_name': user[2],
                'email': user[3],
                'phone': user[4],
                'role': user[5],
                'is_active': user[6]
            }
        return None
    
    def get_all_users(self, role=None):
        """Get all users or users by role"""
        self.connect()
        if role:
            self.cursor.execute('SELECT * FROM users WHERE role = ? ORDER BY full_name', (role,))
        else:
            self.cursor.execute('SELECT * FROM users ORDER BY role, full_name')
        users = self.cursor.fetchall()
        self.close()
        return users
    
    def search_user(self, search_term):
        """Search users by name, username, or email"""
        self.connect()
        self.cursor.execute('''
            SELECT * FROM users 
            WHERE full_name LIKE ? OR username LIKE ? OR email LIKE ?
        ''', (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
        users = self.cursor.fetchall()
        self.close()
        return users
        
    def get_all_students(self):
        """Get all students"""
        self.connect()
        self.cursor.execute('SELECT * FROM students ORDER BY student_name')
        students = self.cursor.fetchall()
        self.close()
        return students
        
    def search_student(self, search_term):
        """Search student by name"""
        self.connect()
        self.cursor.execute('''
            SELECT * FROM students 
            WHERE student_name LIKE ? OR aadhaar_number LIKE ?
        ''', (f'%{search_term}%', f'%{search_term}%'))
        students = self.cursor.fetchall()
        self.close()
        return students
        
    def get_student_marks(self, student_id):
        """Get all marks for a student"""
        self.connect()
        self.cursor.execute('''
            SELECT subject, test_day, marks, max_marks
            FROM marks
            WHERE student_id = ?
            ORDER BY subject, test_day
        ''', (student_id,))
        marks = self.cursor.fetchall()
        self.close()
        return marks
        
    def get_topper_list(self, limit=10):
        """Get top students based on total marks"""
        self.connect()
        self.cursor.execute('''
            SELECT 
                s.student_id,
                s.student_name,
                s.class_room,
                s.specialization,
                SUM(m.marks) as total_marks,
                ROUND(AVG(m.marks), 2) as average_marks
            FROM students s
            JOIN marks m ON s.student_id = m.student_id
            GROUP BY s.student_id
            ORDER BY total_marks DESC
            LIMIT ?
        ''', (limit,))
        toppers = self.cursor.fetchall()
        self.close()
        return toppers
        
    def add_marks(self, student_id, subject, test_day, marks, teacher_name='Teacher'):
        """Add marks for a student"""
        self.connect()
        self.cursor.execute('''
            INSERT INTO marks (student_id, subject, test_day, marks, uploaded_by)
            VALUES (?, ?, ?, ?, ?)
        ''', (student_id, subject, test_day, marks, teacher_name))
        self.conn.commit()
        self.close()
        
    def delete_student(self, student_id):
        """Delete a student and all their marks"""
        self.connect()
        self.cursor.execute('DELETE FROM students WHERE student_id = ?', (student_id,))
        self.conn.commit()
        self.close()
        
    def get_subject_wise_marks(self, student_id):
        """Get subject-wise total marks for a student"""
        self.connect()
        self.cursor.execute('''
            SELECT 
                subject,
                SUM(marks) as total_marks,
                COUNT(*) as num_tests,
                ROUND(AVG(marks), 2) as average
            FROM marks
            WHERE student_id = ?
            GROUP BY subject
            ORDER BY subject
        ''', (student_id,))
        subject_marks = self.cursor.fetchall()
        self.close()
        return subject_marks


if __name__ == '__main__':
    # Initialize database
    db = Database()
    db.create_tables()
    db.generate_sample_data(100)
    db.create_default_users()
    print("\n🎉 Database setup complete!")
    print("\n📋 Default Login Credentials:")
    print("=" * 60)
    print("👨‍💼 Admin:")
    print("   Username: admin | Password: admin123")
    print("\n🎓 Principal:")
    print("   Username: principal | Password: principal123")
    print("\n👨‍🏫 Teachers:")
    print("   Username: teacher1 | Password: teacher123")
    print("   Username: teacher2 | Password: teacher123")
    print("   Username: teacher3 | Password: teacher123")
    print("\n🚌 Bus Drivers:")
    print("   Username: driver1 | Password: driver123")
    print("   Username: driver2 | Password: driver123")
    print("   Username: driver3 | Password: driver123")
    print("\n👨‍👩‍👧 Parents (for first 10 students):")
    print("   Username: parent1 to parent10 | Password: parent1123 to parent10123")
    print("\n🎒 Students (for first 10 students):")
    print("   Username: student1 to student10 | Password: student1123 to student10123")
    print("=" * 60)
