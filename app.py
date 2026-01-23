from fastapi import FastAPI, HTTPException, Request, Response, Cookie
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import Optional, List
import uvicorn
from database import Database
import os
import secrets

app = FastAPI(title="Student Management System")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Simple session storage (in production, use Redis or similar)
sessions = {}

# Pydantic models for request validation
class LoginRequest(BaseModel):
    username: str
    password: str

class StudentCreate(BaseModel):
    student_name: str
    father_name: str
    mother_name: str
    aadhaar_number: str
    class_room: str
    bus_number: str
    route_number: str
    specialization: str

class MarksCreate(BaseModel):
    student_id: int
    subject: str
    test_day: str
    marks: int
    uploaded_by: str = "Teacher"

class UserCreate(BaseModel):
    username: str
    password: str
    full_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    role: str

# Initialize database
db = Database()

def get_current_user(session_id: Optional[str] = Cookie(None)):
    """Get current user from session"""
    if session_id and session_id in sessions:
        return sessions[session_id]
    return None

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    if not os.path.exists('student_management.db'):
        db.create_tables()
        db.generate_sample_data(100)
        db.create_default_users()
        print("✅ Database initialized with 100 students and default users")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request, session_id: Optional[str] = Cookie(None)):
    """Render login or home page based on session"""
    user = get_current_user(session_id)
    if not user:
        return templates.TemplateResponse("login.html", {"request": request})
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "user": user
    })

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Render login page"""
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/api/login")
async def login(login_data: LoginRequest, response: Response):
    """Authenticate user"""
    user = db.authenticate_user(login_data.username, login_data.password)
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    # Create session
    session_id = secrets.token_urlsafe(32)
    sessions[session_id] = user
    
    # Set cookie
    response.set_cookie(
        key="session_id",
        value=session_id,
        httponly=True,
        max_age=86400,  # 24 hours
        samesite="lax"
    )
    
    return {
        "success": True,
        "message": "Login successful",
        "user": user
    }

@app.post("/api/logout")
async def logout(response: Response, session_id: Optional[str] = Cookie(None)):
    """Logout user"""
    if session_id and session_id in sessions:
        del sessions[session_id]
    
    response.delete_cookie("session_id")
    return {"success": True, "message": "Logged out successfully"}

@app.get("/api/current-user")
async def get_current_user_info(session_id: Optional[str] = Cookie(None)):
    """Get current user information"""
    user = get_current_user(session_id)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return {"success": True, "user": user}

@app.get("/api/users")
async def get_all_users_api(role: Optional[str] = None, session_id: Optional[str] = Cookie(None)):
    """Get all users (admin only)"""
    user = get_current_user(session_id)
    if not user or user['role'] not in ['admin', 'principal']:
        raise HTTPException(status_code=403, detail="Access denied")
    
    try:
        users = db.get_all_users(role)
        return {
            "success": True,
            "count": len(users),
            "users": [
                {
                    "user_id": u[0],
                    "username": u[1],
                    "full_name": u[3],
                    "email": u[4],
                    "phone": u[5],
                    "role": u[6],
                    "is_active": u[7]
                }
                for u in users
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/users/search/{search_term}")
async def search_users_api(search_term: str, session_id: Optional[str] = Cookie(None)):
    """Search users"""
    user = get_current_user(session_id)
    if not user or user['role'] not in ['admin', 'principal', 'teacher']:
        raise HTTPException(status_code=403, detail="Access denied")
    
    try:
        users = db.search_user(search_term)
        return {
            "success": True,
            "count": len(users),
            "users": [
                {
                    "user_id": u[0],
                    "username": u[1],
                    "full_name": u[3],
                    "email": u[4],
                    "phone": u[5],
                    "role": u[6]
                }
                for u in users
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/students")
async def get_all_students(session_id: Optional[str] = Cookie(None)):
    """Get all students"""
    user = get_current_user(session_id)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        students = db.get_all_students()
        
        # If parent, filter to show only their child
        if user['role'] == 'parent':
            db.connect()
            db.cursor.execute('''
                SELECT student_id FROM students WHERE parent_user_id = ?
            ''', (user['user_id'],))
            child_ids = [row[0] for row in db.cursor.fetchall()]
            db.close()
            students = [s for s in students if s[0] in child_ids]
        
        # If student, filter to show only themselves
        elif user['role'] == 'student':
            db.connect()
            db.cursor.execute('''
                SELECT student_id FROM students WHERE user_id = ?
            ''', (user['user_id'],))
            student_id = db.cursor.fetchone()
            db.close()
            if student_id:
                students = [s for s in students if s[0] == student_id[0]]
            else:
                students = []
        
        return {
            "success": True,
            "count": len(students),
            "students": [
                {
                    "student_id": s[0],
                    "student_name": s[1],
                    "father_name": s[2],
                    "mother_name": s[3],
                    "aadhaar_number": s[4],
                    "class_room": s[5],
                    "bus_number": s[6],
                    "route_number": s[7],
                    "specialization": s[8]
                }
                for s in students
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/students/search/{search_term}")
async def search_students(search_term: str):
    """Search students by name or aadhaar"""
    try:
        students = db.search_student(search_term)
        if not students:
            return {"success": False, "message": "No students found", "students": []}
        
        return {
            "success": True,
            "count": len(students),
            "students": [
                {
                    "student_id": s[0],
                    "student_name": s[1],
                    "father_name": s[2],
                    "mother_name": s[3],
                    "aadhaar_number": s[4],
                    "class_room": s[5],
                    "bus_number": s[6],
                    "route_number": s[7],
                    "specialization": s[8]
                }
                for s in students
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/students/{student_id}")
async def get_student_details(student_id: int):
    """Get complete student details with marks"""
    try:
        students = db.get_all_students()
        student = next((s for s in students if s[0] == student_id), None)
        
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        
        # Get marks
        marks = db.get_student_marks(student_id)
        subject_marks = db.get_subject_wise_marks(student_id)
        
        # Calculate total marks
        total_marks = sum(m[2] for m in marks)
        
        return {
            "success": True,
            "student": {
                "student_id": student[0],
                "student_name": student[1],
                "father_name": student[2],
                "mother_name": student[3],
                "aadhaar_number": student[4],
                "class_room": student[5],
                "bus_number": student[6],
                "route_number": student[7],
                "specialization": student[8]
            },
            "total_marks": total_marks,
            "marks_detail": [
                {
                    "subject": m[0],
                    "test_day": m[1],
                    "marks": m[2],
                    "max_marks": m[3]
                }
                for m in marks
            ],
            "subject_wise": [
                {
                    "subject": sm[0],
                    "total": sm[1],
                    "tests": sm[2],
                    "average": sm[3]
                }
                for sm in subject_marks
            ]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/toppers")
async def get_toppers(limit: int = 10):
    """Get topper list"""
    try:
        toppers = db.get_topper_list(limit)
        return {
            "success": True,
            "count": len(toppers),
            "toppers": [
                {
                    "rank": idx + 1,
                    "student_id": t[0],
                    "student_name": t[1],
                    "class_room": t[2],
                    "specialization": t[3],
                    "total_marks": t[4],
                    "average_marks": t[5]
                }
                for idx, t in enumerate(toppers)
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/marks")
async def upload_marks(marks_data: MarksCreate):
    """Upload marks for a student"""
    try:
        db.add_marks(
            marks_data.student_id,
            marks_data.subject,
            marks_data.test_day,
            marks_data.marks,
            marks_data.uploaded_by
        )
        return {
            "success": True,
            "message": "Marks uploaded successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/students/{student_id}")
async def delete_student(student_id: int):
    """Delete a student"""
    try:
        db.delete_student(student_id)
        return {
            "success": True,
            "message": "Student deleted successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/students")
async def create_student(student: StudentCreate):
    """Create a new student"""
    try:
        db.connect()
        db.cursor.execute('''
            INSERT INTO students 
            (student_name, father_name, mother_name, aadhaar_number, 
             class_room, bus_number, route_number, specialization)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            student.student_name,
            student.father_name,
            student.mother_name,
            student.aadhaar_number,
            student.class_room,
            student.bus_number,
            student.route_number,
            student.specialization
        ))
        db.conn.commit()
        student_id = db.cursor.lastrowid
        db.close()
        
        return {
            "success": True,
            "message": "Student created successfully",
            "student_id": student_id
        }
    except Exception as e:
        db.close()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/stats")
async def get_statistics():
    """Get overall statistics"""
    try:
        db.connect()
        
        # Total students
        db.cursor.execute('SELECT COUNT(*) FROM students')
        total_students = db.cursor.fetchone()[0]
        
        # Total marks entries
        db.cursor.execute('SELECT COUNT(*) FROM marks')
        total_marks = db.cursor.fetchone()[0]
        
        # Average marks
        db.cursor.execute('SELECT ROUND(AVG(marks), 2) FROM marks')
        avg_marks = db.cursor.fetchone()[0]
        
        # Classes count
        db.cursor.execute('SELECT COUNT(DISTINCT class_room) FROM students')
        total_classes = db.cursor.fetchone()[0]
        
        db.close()
        
        return {
            "success": True,
            "stats": {
                "total_students": total_students,
                "total_marks_entries": total_marks,
                "average_marks": avg_marks,
                "total_classes": total_classes
            }
        }
    except Exception as e:
        db.close()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
