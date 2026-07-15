from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from classroom_service import get_classroom_by_id, count_students_in_classroom


def create_student(db: Session, data: schemas.StudentCreate) -> models.Student:
    classroom = get_classroom_by_id(db, data.classroom_id)

    if classroom.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Lớp học đã đóng"
        )

    current_count = count_students_in_classroom(db, data.classroom_id)

    if current_count >= classroom.capacity:
        raise HTTPException(
            status_code=400,
            detail="Lớp học đã đủ sinh viên"
        )

    student = models.Student(
        student_code=data.student_code,
        full_name=data.full_name,
        classroom_id=data.classroom_id
    )

    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def get_student_by_id(db: Session, student_id: int) -> models.Student:
    student = (
        db.query(models.Student)
        .filter(models.Student.id == student_id)
        .first()
    )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Sinh viên không tồn tại"
        )

    return student


def transfer_student(db: Session, student_id: int, data: schemas.TransferClassRequest) -> models.Student:
    student = get_student_by_id(db, student_id)

    target_classroom = get_classroom_by_id(db, data.new_classroom_id)

    if target_classroom.status == "CLOSED":
        raise HTTPException(
            status_code=400,
            detail="Lớp học đã đóng"
        )

    current_count = count_students_in_classroom(db, data.new_classroom_id)

    if current_count >= target_classroom.capacity:
        raise HTTPException(
            status_code=400,
            detail="Lớp học đã đủ sinh viên"
        )

    student.classroom_id = data.new_classroom_id
    db.commit()
    db.refresh(student)
    return student