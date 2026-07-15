from pydantic import BaseModel, ConfigDict


# Class Schemas
class ClassCreate(BaseModel):
    """Yeni sınıf oluştururken kullanılacak schema"""
    name: str


class ClassResponse(BaseModel):
    """Sınıf bilgisini döndürürken kullanılacak schema"""
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


# Student Schemas
class StudentCreate(BaseModel):
    """Yeni öğrenci eklerken kullanılacak schema"""
    first_name: str
    last_name: str
    student_number: str
    class_id: int | None = None


class StudentUpdate(BaseModel):
    """Var olan öğrenciyi güncellerken kullanılacak schema"""
    first_name: str
    last_name: str
    student_number: str
    class_id: int | None = None


class StudentResponse(BaseModel):
    """Öğrenci bilgisini döndürürken kullanılacak schema"""
    id: int
    first_name: str
    last_name: str
    student_number: str
    class_id: int | None

    model_config = ConfigDict(from_attributes=True)
