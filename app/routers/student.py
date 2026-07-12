from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.student import StudentCreate, StudentResponse
from app.services import student as student_service

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/", response_model=list[StudentResponse])
def read_all(db: Session = Depends(get_db)):
    students = student_service.get_all(db)
    formatted_data = []
    for s in students:
        formatted_data.append({
            "id": s.id,
            "full_name": s.full_name,
            "email": s.email,
            "major": s.major,
            "gpa": s.gpa
        })
    return formatted_data

@router.get("/{student_id}", response_model=StudentResponse)
def read_one(student_id: int, db: Session = Depends(get_db)):
    student = student_service.get_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "major": student.major,
        "gpa": student.gpa
    }

@router.post("/", response_model=StudentResponse)
def create_student(item: StudentCreate, db: Session = Depends(get_db)):
    student = student_service.create(db, item)
    return {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "major": student.major,
        "gpa": student.gpa
    }

@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, item: StudentCreate, db: Session = Depends(get_db)):
    student = student_service.update(db, student_id, item)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "major": student.major,
        "gpa": student.gpa
    }

@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = student_service.delete(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}