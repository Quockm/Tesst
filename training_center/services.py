from __future__ import annotations

from datetime import datetime
from typing import Dict, List

from training_center.models import Course, Enrollment, ExamResult, Payment, Student
from training_center.repositories import RepositoryAdapter


class TrainingCenterService:
    def __init__(self, repo: RepositoryAdapter):
        self.repo = repo

    def bootstrap(self) -> None:
        self.repo.repository.ensure_tabs()

    def add_student(self, student_id: str, name: str, phone: str, email: str = "") -> Student:
        student = Student(student_id=student_id, name=name, phone=phone, email=email)
        self.repo.save("students", student)
        return student

    def create_course(self, code: str, name: str) -> Course:
        course = Course(code=code, name=name)
        self.repo.save("courses", course)
        return course

    def enroll_student(self, enrollment_id: str, student_id: str, course_code: str) -> Enrollment:
        enrollment = Enrollment(
            enrollment_id=enrollment_id,
            student_id=student_id,
            course_code=course_code,
        )
        self.repo.save("enrollments", enrollment)
        return enrollment

    def record_exam(self, exam_id: str, student_id: str, result: str, score: float | None = None) -> ExamResult:
        exam = ExamResult(exam_id=exam_id, student_id=student_id, result=result, score=score)
        self.repo.save("exams", exam)
        if result.lower() == "pass":
            self.repo.update_status("students", "student_id", student_id, "completed")
        return exam

    def record_payment(self, payment_id: str, student_id: str, amount: float, method: str) -> Payment:
        payment = Payment(
            payment_id=payment_id,
            student_id=student_id,
            amount=amount,
            method=method,
        )
        self.repo.save("payments", payment)
        return payment

    def generate_report(self) -> Dict[str, int]:
        students = self.repo.all("students")
        enrollments = self.repo.all("enrollments")
        exams = self.repo.all("exams")
        return {
            "students": len(students),
            "enrollments": len(enrollments),
            "exams": len(exams),
            "report_generated_at": datetime.utcnow().isoformat(),
        }

    def list_students(self) -> List[Dict[str, str]]:
        return self.repo.all("students")
