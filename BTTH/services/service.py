from sqlalchemy.orm import Session

from models.student import Student
from models.course import Course
from models.enrollment import Enrollment
from sqlalchemy.orm import joinedload
from schemas.enrollment import EnrollmentCreate

def get_student_detail_service(student_id: int, db: Session):
    # student = db.query(Student).filter(Student.id == student_id).first()
    student = (db.query(Student).options(joinedload(Student.department), joinedload(Student.courses))
    .filter(Student.id == student_id)
    .first()
)
    return student


def create_enrollment_service(enrollment: EnrollmentCreate,db: Session):
    student = db.query(Student).filter(Student.id == enrollment.student_id).first()

    if student is None:
        return None

    if student.status != "ACTIVE":
        return "STUDENT_INACTIVE"

    course = db.query(Course).filter(Course.id == enrollment.course_id).first()

    if course is None:
        return "COURSE_NOT_FOUND"

    if course.status != "OPEN":
        return "COURSE_CLOSED"

    existed = db.query(Enrollment).filter(
            Enrollment.student_id == enrollment.student_id,
            Enrollment.course_id == enrollment.course_id
        ).first()
    

    if existed:
        return "ALREADY_ENROLLED"

    new_enrollment = Enrollment(**enrollment.model_dump())

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment