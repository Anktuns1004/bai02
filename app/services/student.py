from sqlalchemy.orm import Session
from app.models.student import Student
from app.schemas.student import StudentCreate

def get_all(db: Session):
    return db.query(Student).all()

def get_by_id(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()

def create(db: Session, item: StudentCreate):
    new_student = Student(
        full_name=item.full_name,
        email=item.email,
        major=item.major,
        gpa=item.gpa
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def update(db: Session, student_id: int, item: StudentCreate):
    db_student = get_by_id(db, student_id)
    if db_student:
        db_student.full_name = item.full_name
        db_student.email = item.email
        db_student.major = item.major
        db_student.gpa = item.gpa
        db.commit()
        db.refresh(db_student)
    return db_student

def delete(db: Session, student_id: int):
    db_student = get_by_id(db, student_id)
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student