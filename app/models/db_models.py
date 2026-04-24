from sqlalchemy import Column, Integer, String, Text
from app.database import Base

class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key = True, index = True)
    filename = Column(String, nullable = False)
    filepath = Column(String, nullable = False)
    extracted_text = Column(Text, nullable = False)

class Job(Base): 
    __tablename__ = "jobs"

    id = Column(Integer, primary_key = True, index = True)
    title = Column(String, nullable = False)
    company = Column(String, nullable = False)
    description = Column(Text, nullable = False)
    skills = Column(String, nullable = True)
