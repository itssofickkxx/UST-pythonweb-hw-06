from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from faker import Faker
import random

from models.db_models import Group, Student, Teacher, Subject, Grade

fake = Faker()

engine = create_engine("postgresql+psycopg2://postgres:123456@localhost:5432/postgres")
Session = sessionmaker(bind=engine)
session = Session()

# ---------------- GROUPS ----------------
groups = [Group(name=name) for name in ["A1", "B2", "C3"]]
session.add_all(groups)
session.commit()

# ---------------- TEACHERS ----------------
teachers = [Teacher(name=fake.name()) for _ in range(4)]
session.add_all(teachers)
session.commit()

# ---------------- SUBJECTS ----------------
subjects = [
    Subject(
        name=fake.job(),
        teacher=random.choice(teachers)
    )
    for _ in range(6)
]
session.add_all(subjects)
session.commit()

# ---------------- STUDENTS ----------------
students = [
    Student(
        name=fake.name(),
        group=random.choice(groups)
    )
    for _ in range(40)
]
session.add_all(students)
session.commit()

# ---------------- GRADES ----------------
grades = []

for student in students:
    for _ in range(random.randint(10, 20)):
        grades.append(
            Grade(
                grade=random.randint(1, 12),
                student=student,
                subject=random.choice(subjects)
                # created_at автоматично через func.now()
            )
        )

session.add_all(grades)
session.commit()

print("Seed done")