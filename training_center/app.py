from __future__ import annotations

import argparse
import uuid

from training_center.config import load_settings
from training_center.repositories import GoogleSheetsRepository, RepositoryAdapter
from training_center.services import TrainingCenterService


def build_service() -> TrainingCenterService:
    settings = load_settings()
    repository = GoogleSheetsRepository(settings)
    adapter = RepositoryAdapter(repository)
    return TrainingCenterService(adapter)


def handle_bootstrap(service: TrainingCenterService, _args: argparse.Namespace) -> None:
    service.bootstrap()
    print("✅ Google Sheet tabs ensured")


def handle_add_student(service: TrainingCenterService, args: argparse.Namespace) -> None:
    student_id = args.student_id or f"STU-{uuid.uuid4().hex[:4].upper()}"
    student = service.add_student(student_id=student_id, name=args.name, phone=args.phone, email=args.email)
    print(f"✅ Added student {student.student_id}")


def handle_create_course(service: TrainingCenterService, args: argparse.Namespace) -> None:
    course = service.create_course(code=args.code, name=args.name)
    print(f"✅ Created course {course.code}")


def handle_enroll(service: TrainingCenterService, args: argparse.Namespace) -> None:
    enrollment_id = args.enrollment_id or f"ENR-{uuid.uuid4().hex[:4].upper()}"
    enrollment = service.enroll_student(
        enrollment_id=enrollment_id, student_id=args.student_id, course_code=args.course_code
    )
    print(f"✅ Enrolled {enrollment.student_id} to {enrollment.course_code}")


def handle_record_exam(service: TrainingCenterService, args: argparse.Namespace) -> None:
    exam_id = args.exam_id or f"EXM-{uuid.uuid4().hex[:4].upper()}"
    service.record_exam(exam_id=exam_id, student_id=args.student_id, result=args.result, score=args.score)
    print(f"✅ Exam result recorded for {args.student_id}")


def handle_record_payment(service: TrainingCenterService, args: argparse.Namespace) -> None:
    payment_id = args.payment_id or f"PAY-{uuid.uuid4().hex[:4].upper()}"
    service.record_payment(
        payment_id=payment_id,
        student_id=args.student_id,
        amount=args.amount,
        method=args.method,
    )
    print(f"✅ Payment recorded for {args.student_id}")


def handle_report(service: TrainingCenterService, _args: argparse.Namespace) -> None:
    report = service.generate_report()
    for key, value in report.items():
        print(f"{key}: {value}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Driving school admin CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    bootstrap = sub.add_parser("bootstrap", help="Create tabs in Google Sheet")
    bootstrap.set_defaults(func=handle_bootstrap)

    add_student = sub.add_parser("add-student", help="Add a new student")
    add_student.add_argument("--name", required=True)
    add_student.add_argument("--phone", required=True)
    add_student.add_argument("--email", default="")
    add_student.add_argument("--student-id", default="")
    add_student.set_defaults(func=handle_add_student)

    create_course = sub.add_parser("create-course", help="Create a new course")
    create_course.add_argument("--code", required=True)
    create_course.add_argument("--name", required=True)
    create_course.set_defaults(func=handle_create_course)

    enroll = sub.add_parser("enroll", help="Enroll a student in course")
    enroll.add_argument("--student-id", required=True)
    enroll.add_argument("--course-code", required=True)
    enroll.add_argument("--enrollment-id", default="")
    enroll.set_defaults(func=handle_enroll)

    record_exam = sub.add_parser("record-exam", help="Record exam result")
    record_exam.add_argument("--student-id", required=True)
    record_exam.add_argument("--result", required=True, choices=["pass", "fail"])
    record_exam.add_argument("--score", type=float)
    record_exam.add_argument("--exam-id", default="")
    record_exam.set_defaults(func=handle_record_exam)

    record_payment = sub.add_parser("record-payment", help="Record payment")
    record_payment.add_argument("--student-id", required=True)
    record_payment.add_argument("--amount", type=float, required=True)
    record_payment.add_argument("--method", required=True)
    record_payment.add_argument("--payment-id", default="")
    record_payment.set_defaults(func=handle_record_payment)

    report = sub.add_parser("report", help="Generate summary report")
    report.set_defaults(func=handle_report)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    service = build_service()
    args.func(service, args)


if __name__ == "__main__":
    main()
