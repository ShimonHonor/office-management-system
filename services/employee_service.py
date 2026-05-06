from models import Employee, db
from datetime import date

class EmployeeService:
    @staticmethod
    def get_all_employees(sort_by=None):
        query = Employee.query
        if sort_by == "seniority":
            query = query.order_by(Employee.hire_date.asc())
        
        employees = query.all()
        for emp in employees:
            emp.seniority = (date.today() - emp.hire_date).days // 365
        return employees

    @staticmethod
    def get_employee_by_id(emp_id):
        return Employee.query.get(emp_id)

    @staticmethod
    def add_employee(data):
        new_emp = Employee(
            name=data['name'],
            department=data['department'],
            salary=int(data['salary']),
            hire_date=date.fromisoformat(data['hire_date']),
            office_id=int(data['office_id']) if data.get('office_id') else None
        )
        db.session.add(new_emp)
        db.session.commit()

    @staticmethod
    def update_employee(emp_id, data):
        employee = Employee.query.get(emp_id)
        if employee:
            employee.name = data['name']
            employee.department = data['department']
            employee.salary = int(data['salary'])
            employee.hire_date = date.fromisoformat(data['hire_date'])
            employee.office_id = int(data['office_id']) if data.get('office_id') else None
            db.session.commit()

    @staticmethod
    def delete_employee(emp_id):
        employee = Employee.query.get(emp_id)
        if employee:
            db.session.delete(employee)
            db.session.commit()