from sqlalchemy.orm import Session

from . import models, schemas


# Class CRUD

def get_classes(db: Session):
    return db.query(models.Class).order_by(models.Class.id).all()


def get_class(db: Session, class_id: int):
    return db.query(models.Class).filter(models.Class.id == class_id).first()


def create_class(db: Session, class_data: schemas.ClassCreate):
    class_dict = class_data.model_dump()
    db_class = models.Class(**class_dict)
    db.add(db_class)
    db.commit()
    db.refresh(db_class)
    return db_class


def delete_class(db: Session, class_obj: models.Class):
    db.delete(class_obj)
    db.commit()
    return class_obj


# Student CRUD

def get_students(db: Session):
    return db.query(models.Student).order_by(models.Student.id).all()


def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()


def get_student_by_number(db: Session, student_number: str):
    return db.query(models.Student).filter(models.Student.student_number == student_number).first()


def create_student(db: Session, student_data: schemas.StudentCreate):
    student_dict = student_data.model_dump()
    db_student = models.Student(**student_dict)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def update_student(db: Session, student_obj: models.Student, student_data: schemas.StudentUpdate):
    update_data = student_data.model_dump()
    student_obj.first_name = update_data["first_name"]
    student_obj.last_name = update_data["last_name"]
    student_obj.student_number = update_data["student_number"]
    student_obj.class_id = update_data["class_id"]
    db.commit()
    db.refresh(student_obj)
    return student_obj


def delete_student(db: Session, student_obj: models.Student):
    db.delete(student_obj)
    db.commit()
    return student_ob
