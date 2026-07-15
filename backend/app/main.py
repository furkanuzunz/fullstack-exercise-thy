from fastapi import Depends, FastAPI, HTTPException, status, Response
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .database import Base, engine, get_db, SessionLocal

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)


def seed_initial_classes() -> None:
    session = SessionLocal()
    try:
        existing_names = {db_class.name for db_class in crud.get_classes(session)}
        for class_name in ["1", "2", "3"]:
            if class_name not in existing_names:
                crud.create_class(session, schemas.ClassCreate(name=class_name))
    finally:
        session.close()


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    seed_initial_classes()


@app.get("/")
async def root():
    return {"message": "Student Management API is running"}


@app.get("/classes", response_model=list[schemas.ClassResponse])
@app.get("/api/classes", response_model=list[schemas.ClassResponse])
def read_classes(db: Session = Depends(get_db)):
    return crud.get_classes(db)


@app.post(
    "/classes",
    response_model=schemas.ClassResponse,
    status_code=status.HTTP_201_CREATED,
)
@app.post(
    "/api/classes",
    response_model=schemas.ClassResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_class(class_data: schemas.ClassCreate, db: Session = Depends(get_db)):
    existing_classes = crud.get_classes(db)
    if any(db_class.name == class_data.name for db_class in existing_classes):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A class with this name already exists.",
        )
    return crud.create_class(db, class_data)


@app.delete("/classes/{class_id}")
@app.delete("/api/classes/{class_id}")
def delete_class(class_id: int, db: Session = Depends(get_db)):
    class_obj = crud.get_class(db, class_id)
    if class_obj is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Class not found.",
        )
    if class_obj.students:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete class with assigned students.",
        )
    crud.delete_class(db, class_obj)
    return {"message": "Class deleted successfully."}


@app.get("/students", response_model=list[schemas.StudentResponse])
@app.get("/api/students", response_model=list[schemas.StudentResponse])
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


@app.post(
    "/students",
    response_model=schemas.StudentResponse,
    status_code=status.HTTP_201_CREATED,
)
@app.post(
    "/api/students",
    response_model=schemas.StudentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_student(student_data: schemas.StudentCreate, db: Session = Depends(get_db)):
    existing_student = crud.get_student_by_number(db, student_data.student_number)
    if existing_student is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A student with this number already exists.",
        )
    if student_data.class_id is not None:
        class_obj = crud.get_class(db, student_data.class_id)
        if class_obj is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Class not found.",
            )
    return crud.create_student(db, student_data)


@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
@app.put("/api/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, student_data: schemas.StudentUpdate, db: Session = Depends(get_db)):
    student_obj = crud.get_student(db, student_id)
    if student_obj is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found.",
        )
    existing_student = crud.get_student_by_number(db, student_data.student_number)
    if existing_student is not None and existing_student.id != student_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A student with this number already exists.",
        )
    if student_data.class_id is not None:
        class_obj = crud.get_class(db, student_data.class_id)
        if class_obj is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Class not found.",
            )
    return crud.update_student(db, student_obj, student_data)


@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
@app.delete("/api/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student_obj = crud.get_student(db, student_id)
    if student_obj is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found.",
        )
    try:
        crud.delete_student(db, student_obj)
    except Exception as e:
        if crud.get_student(db, student_id) is None:
            return Response(status_code=status.HTTP_204_NO_CONTENT)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

    return Response(status_code=status.HTTP_204_NO_CONTENT)
