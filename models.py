from pydantic import BaseModel, HttpUrl
from typing import Optional

class University(BaseModel):
    university_id: int
    university_name: str
    country: str
    city: str
    website: str

class Course(BaseModel):
    course_id: int
    university_id: int
    course_name: str
    level: str
    discipline: str
    duration: Optional[str] = "N/A"
    fees: Optional[str] = "N/A"
    eligibility: Optional[str] = "N/A"
