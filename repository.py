from sqlalchemy.orm import Session
from models import Employee


class EmployeeRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_employee(self, name: str):
        return (
            self.db.query(Employee)
            .filter(Employee.name == name)
            .first()
        )

    def get_salary(self, name: str):
        employee = self.get_employee(name)

        if employee:
            return employee.salary

        return None

    def get_department(self, name: str):
        employee = self.get_employee(name)

        if employee:
            return employee.department

        return None