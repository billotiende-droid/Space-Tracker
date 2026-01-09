from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy_serializer import SerializerMixin


metadata = MetaData ()

db = SQLAlchemy (metadata=metadata)

class Mentor(db.Model, SerializerMixin):

    __tablename__ = "mentors"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)

    # One mentor many cohorts

    cohorts = db.relationship("Cohort", back_populates="mentor", uselist = False)


class Student(db.Model, SerializerMixin):

    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


    cohort_students = db.relationship("CohortStudent", back_populates="student")

class Cohort(db.Model, SerializerMixin):

    __tablename__ = "cohort"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)

    mentor_id = db.Column(db.Integer, db.ForeignKey("mentors.id"), nullable=False)

    #Relationships

    mentor = db.relationship("Mentor", back_populates="cohorts")
    phases = db.relationship("Phase", back_populates="cohort", cascade="all, delete")
    cohort_students = db.relationship("CohortStudent", back_populates="cohort", cascade="all, delete" )

class CohortStudent(db.Model, SerializerMixin):

    __tablename__ = "cohort_students"

    id = db.Column(db.Integer, primary_key=True)

    cohort_id = db.Column(db.Integer, db.ForeignKey("cohort.id"), nullable=False)

    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)

    cohort = db.relationship("Cohort", back_populates="cohort_students")
    student = db.relationship("Student", back_populates="cohort_students")

class Phase(db.Model, SerializerMixin):

    __tablename__ = "phase"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)

    cohort_id = db.Column(db.Integer, db.ForeignKey("cohort.id"), nullable=False)

    cohort = db.relationship("Cohort", back_populates="phases")
