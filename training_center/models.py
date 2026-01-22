from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Student:
    student_id: str
    name: str
    phone: str
    email: str = ""
    status: str = "new"


@dataclass
class Course:
    code: str
    name: str
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: str = "planned"


@dataclass
class Instructor:
    instructor_id: str
    name: str
    phone: str
    status: str = "active"


@dataclass
class Vehicle:
    vehicle_id: str
    plate: str
    status: str = "available"


@dataclass
class Enrollment:
    enrollment_id: str
    student_id: str
    course_code: str
    status: str = "active"


@dataclass
class ExamResult:
    exam_id: str
    student_id: str
    result: str
    score: Optional[float] = None
    note: str = ""


@dataclass
class Payment:
    payment_id: str
    student_id: str
    amount: float
    method: str
    status: str = "paid"
