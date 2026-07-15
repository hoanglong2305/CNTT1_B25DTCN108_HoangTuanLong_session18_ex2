from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import schemas
import classroom_service
import student_service
from database import engine, Base, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Classroom Student API")


@app.post(
    "/classrooms",
    response_model=schemas.ClassroomResponse,
    status_code=201
)
def create_classroom(
    data: schemas.ClassroomCreate,
    db: Session = Depends(get_db)
):
    return classroom_service.create_classroom(db, data)


@app.get(
    "/classrooms/{classroom_id}",
    response_model=schemas.ClassroomDetailResponse
)
def get_classroom_detail(
    classroom_id: int,
    db: Session = Depends(get_db)
):
    return classroom_service.get_classroom_detail(db, classroom_id)


@app.post(
    "/students",
    response_model=schemas.StudentResponse,
    status_code=201
)
def create_student(
    data: schemas.StudentCreate,
    db: Session = Depends(get_db)
):
    return student_service.create_student(db, data)


@app.put(
    "/students/{student_id}/transfer",
    response_model=schemas.StudentResponse
)
def transfer_student(
    student_id: int,
    data: schemas.TransferClassRequest,
    db: Session = Depends(get_db)
):
    return student_service.transfer_student(db, student_id, data)