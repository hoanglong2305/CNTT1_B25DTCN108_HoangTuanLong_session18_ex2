from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas


def create_classroom(db: Session, data: schemas.ClassroomCreate) -> models.Classroom:
    classroom = models.Classroom(
        class_name=data.class_name,
        status=data.status,
        capacity=data.capacity
    )
    db.add(classroom)
    db.commit()
    db.refresh(classroom)
    return classroom


def get_classroom_by_id(db: Session, classroom_id: int) -> models.Classroom:
    classroom = (
        db.query(models.Classroom)
        .filter(models.Classroom.id == classroom_id)
        .first()
    )

    if classroom is None:
        raise HTTPException(
            status_code=404,
            detail="Lớp học không tồn tại"
        )

    return classroom


def get_classroom_detail(db: Session, classroom_id: int) -> dict:
    classroom = get_classroom_by_id(db, classroom_id)

    students = (
        db.query(models.Student)
        .filter(models.Student.classroom_id == classroom_id)
        .order_by(models.Student.id)
        .all()
    )

    return {
        "id": classroom.id,
        "class_name": classroom.class_name,
        "status": classroom.status,
        "capacity": classroom.capacity,
        "students": students
    }


def count_students_in_classroom(db: Session, classroom_id: int) -> int:
    return (
        db.query(models.Student)
        .filter(models.Student.classroom_id == classroom_id)
        .count()
    )