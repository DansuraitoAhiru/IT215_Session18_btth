from database import Base
from sqlalchemy import String, Integer, Column, ForeignKey
from sqlalchemy.orm import relationship


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(50), nullable=False)
    status = Column(String(20), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"))


    department = relationship("Department", back_populates="students")
    enrollments = relationship("Enrollment", back_populates="student")