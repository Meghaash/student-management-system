# 🎓 Student Management System

A complete **Student Management System** built with **Python, FastAPI, SQLite, HTML & CSS**.

## ✨ Features

✅ **100+ Pre-loaded Students** with complete information
✅ **SQL Database** - SQLite (can be switched to MySQL/PostgreSQL)
✅ **Teacher Portal** - Upload and manage student marks
✅ **One-Click Topper List** - See top 10 students instantly
✅ **Smart Search** - Search by name or Aadhaar number
✅ **Complete Student Profile**:
   - Student Name
   - Father's Name & Mother's Name
   - Class & Room Number
   - Bus Number & Route
   - Aadhaar Number
   - Subject Specialization
   - Test Marks (Sunday, Monday, Friday)
   - Subject-wise marks breakdown
✅ **Delete Functionality** - Remove students and their records
✅ **Professional UI** - Modern, responsive design

## 📋 Student Information Tracked

Each student has:
- Personal Details (Name, Parents' names)
- Aadhaar Number (12-digit unique ID)
- Class and Room assignment
- Bus Number and Route
- Subject Specialization
- Marks for 7 subjects across 3 test days (21 marks entries per student)
- Total marks and averages

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Extract the project files**
```bash
cd student_management
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Initialize database with 100 students**
```bash
python database.py
```

4. **Run the application**
```bash
python app.py
```

5. **Open in browser**
```
http://localhost:8000
```

## 📂 Project Structure

```
student_management/
│
├── app.py                      # FastAPI backend server
├── database.py                 # Database operations & sample data
├── requirements.txt            # Python dependencies
├── student_management.db       # SQLite database (auto-created)
│
└── templates/
    └── index.html              # Frontend UI
```

## 🎯 API Endpoints

### Students
- `GET /api/students` - Get all students
- `GET /api/students/{id}` - Get student details with marks
- `GET /api/students/search/{term}` - Search students
- `POST /api/students` - Create new student
- `DELETE /api/students/{id}` - Delete student

### Marks
- `POST /api/marks` - Upload marks
- `GET /api/students/{id}` - Get student marks (included in details)

### Analytics
- `GET /api/toppers?limit=10` - Get topper list
- `GET /api/stats` - Get system statistics

## 💡 Usage Examples

### 1. View All Students
- Click on "All Students" tab
- Browse through 100+ pre-loaded students

### 2. Search Student
- Type name or Aadhaar number in search box
- Get instant results
- Click "View Details" to see complete information

### 3. View Topper List
- Click "🏆 Show Topper List" button
- See top 10 students ranked by total marks
- Gold, Silver, Bronze styling for top 3

### 4. Upload Marks
- Go to "Upload Marks" tab
- Enter Student ID
- Select Subject and Test Day
- Enter marks (0-100)
- Submit

### 5. Delete Student
- Find student in list
- Click "Delete" button
- Confirm deletion
- All marks are also deleted (CASCADE)

## 🎨 Features Showcase

### Student Details Modal Shows:
✅ Full Name
✅ Father's & Mother's Name  
✅ Aadhaar Number
✅ Class & Bus Information
✅ Route Number
✅ Subject Specialization
✅ Total Marks across all tests
✅ Subject-wise breakdown with averages

### Dashboard Statistics:
- Total Students Count
- Total Classes
- Average Marks (system-wide)
- Total Marks Entries

## 🔧 Database Schema

### Students Table
```sql
- student_id (Primary Key)
- student_name
- father_name
- mother_name
- aadhaar_number (Unique)
- class_room
- bus_number
- route_number
- specialization
- created_at
```

### Marks Table
```sql
- mark_id (Primary Key)
- student_id (Foreign Key)
- subject
- test_day (Sunday/Monday/Friday)
- marks (0-100)
- max_marks (100)
- uploaded_by (Teacher name)
- uploaded_at
```

## 📊 Sample Data

The system auto-generates 100 students with:
- Realistic Indian names
- Unique 12-digit Aadhaar numbers
- Random class assignments (6-12)
- Bus routes (1-20)
- 7 subjects × 3 test days = 21 marks per student
- Total: 2,100+ marks entries

## 🎓 Interview Demo Points

1. **Full-Stack Development**
   - Python backend with FastAPI
   - SQL database operations
   - RESTful API design
   - Frontend with HTML/CSS/JavaScript

2. **Database Skills**
   - SQL schema design
   - Foreign key relationships
   - CASCADE delete
   - Indexes for performance
   - Aggregation queries

3. **Features Implemented**
   - CRUD operations
   - Search functionality
   - Data analytics (toppers)
   - Form validation
   - Responsive design

4. **Best Practices**
   - Modular code structure
   - Error handling
   - API documentation
   - Clean UI/UX
   - Security considerations

## 🚀 Deployment Options

### Local Development
```bash
python app.py
```

### Production (with Gunicorn)
```bash
pip install gunicorn
gunicorn app:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Docker (Optional)
Create `Dockerfile`:
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## 🔐 Security Notes

- Input validation on all forms
- SQL injection prevention (parameterized queries)
- XSS protection in frontend
- CORS configured for production
- Aadhaar numbers are unique and validated

## 📱 Responsive Design

- Desktop optimized
- Tablet friendly
- Mobile responsive
- Modern gradient UI
- Smooth animations

## 🎯 Future Enhancements

- User authentication (login system)
- Attendance tracking
- Fee management
- Report card generation (PDF)
- Email notifications
- Parent portal
- Export to Excel/CSV
- Advanced analytics dashboard

## 🤝 Support

For interview demo or queries:
- Check the code comments
- Review API documentation
- Test all features before demo
- Prepare to explain database design

## ✅ Interview Checklist

Before presenting:
- [ ] Database initialized with 100 students
- [ ] Server running on localhost:8000
- [ ] All features tested
- [ ] Can explain database schema
- [ ] Can explain API endpoints
- [ ] Can demonstrate search functionality
- [ ] Can show topper list feature
- [ ] Can upload and delete marks
- [ ] Can explain code structure

## 📞 Project Info

**Technology Stack:**
- Backend: Python 3.10+ with FastAPI
- Database: SQLite (production-ready)
- Frontend: HTML5, CSS3, JavaScript (Vanilla)
- API: RESTful design pattern

**Project Complexity:**
- 100+ students with 10+ attributes each
- 2,100+ marks entries
- 7 subjects × 3 test days per student
- Full CRUD operations
- Advanced search and analytics

**Development Time:**
- Database Design: 30 min
- Backend API: 45 min
- Frontend UI: 45 min
- Testing & Polish: 30 min
- **Total: ~2.5 hours**

---

**Good luck with your interview! 🚀**

This project demonstrates:
✅ Database design skills
✅ API development
✅ Frontend development
✅ Full-stack capabilities
✅ Problem-solving approach
