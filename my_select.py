from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker

from models.db_models import Student, Group, Teacher, Subject, Grade

engine = create_engine("postgresql+psycopg2://postgres:123456@localhost:5432/postgres")
Session = sessionmaker(bind=engine)
session = Session()


# 1. 5 студентів з найвищим середнім балом
def select_1():
    return session.query(
        Student.name,
        func.round(func.avg(Grade.grade), 2)
    ).join(Grade)\
     .group_by(Student.id)\
     .order_by(func.avg(Grade.grade).desc())\
     .limit(5).all()


# 2. студент з найвищим балом з предмета
def select_2(subject_id):
    return session.query(
        Student.name,
        func.avg(Grade.grade)
    ).join(Grade)\
     .filter(Grade.subject_id == subject_id)\
     .group_by(Student.id)\
     .order_by(func.avg(Grade.grade).desc())\
     .first()


# 3. середній бал по групах з предмета
def select_3(subject_id):
    return session.query(
        Group.name,
        func.avg(Grade.grade)
    ).select_from(Group)\
     .join(Student)\
     .join(Grade)\
     .filter(Grade.subject_id == subject_id)\
     .group_by(Group.id).all()


# 4. середній бал по всіх оцінках
def select_4():
    return session.query(func.avg(Grade.grade)).scalar()


# 5. курси викладача (ВИПРАВЛЕНО)
def select_5(teacher_id):
    return session.query(
        Subject.name
    ).filter(Subject.teacher_id == teacher_id).all()


# 6. список студентів у групі (ВИПРАВЛЕНО)
def select_6(group_id):
    return session.query(
        Student.name
    ).filter(Student.group_id == group_id).all()


# 7. оцінки студентів у групі з предмета
def select_7(group_id, subject_id):
    return session.query(
        Student.name,
        Grade.grade
    ).join(Grade)\
     .filter(
         Student.group_id == group_id,
         Grade.subject_id == subject_id
     ).all()


# 8. середній бал викладача
def select_8(teacher_id):
    return session.query(func.avg(Grade.grade))\
        .join(Subject)\
        .filter(Subject.teacher_id == teacher_id)\
        .scalar()


# 9. курси студента
def select_9(student_id):
    return session.query(Subject.name)\
        .join(Grade)\
        .filter(Grade.student_id == student_id)\
        .distinct().all()


# 10. курси студента у конкретного викладача
def select_10(student_id, teacher_id):
    return session.query(Subject.name)\
        .join(Grade)\
        .filter(
            Grade.student_id == student_id,
            Subject.teacher_id == teacher_id
        ).distinct().all()