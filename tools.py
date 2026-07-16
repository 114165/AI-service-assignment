from database import SessionLocal
from repository import EmployeeRepository


class ToolContext:
    def __init__(self):
        self.calls = 0
        self.history = []


def tool_factory(context):

    def get_salary(name):

        context.calls += 1
        context.history.append(f"salary checked for {name}")

        db = SessionLocal()

        try:
            repo = EmployeeRepository(db)
            return repo.get_salary(name)
        finally:
            db.close()

    def get_department(name):

        context.calls += 1
        context.history.append(f"department checked for {name}")

        db = SessionLocal()

        try:
            repo = EmployeeRepository(db)
            return repo.get_department(name)
        finally:
            db.close()

    return {
        "get_salary": get_salary,
        "get_department": get_department
    }