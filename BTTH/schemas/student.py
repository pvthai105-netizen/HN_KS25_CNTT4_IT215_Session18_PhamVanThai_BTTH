from pydantic import BaseModel, ConfigDict

from schemas.department import DepartmentResponse
from schemas.course import CourseResponse


class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str

    department: DepartmentResponse

    courses: list[CourseResponse]

    model_config = ConfigDict(from_attributes=True)