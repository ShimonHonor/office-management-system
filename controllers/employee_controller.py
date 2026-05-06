from flask import Blueprint, render_template, request, redirect, url_for
from services.employee_service import EmployeeService
from models import Office

employee_bp = Blueprint('employee', __name__)

@employee_bp.route('/employees')
def list_employees():
    s = request.args.get('sort')
    employees = EmployeeService.get_all_employees(s)
    return render_template('employees.html', employees=employees)

@employee_bp.route('/employees/add', methods=['GET', 'POST'])
def add_employee():
    if request.method == 'POST':
        EmployeeService.add_employee(request.form)
        return redirect(url_for('employee.list_employees'))
    offices = Office.query.all()
    return render_template('add_employee.html', offices=offices)

@employee_bp.route('/employees/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):
    if request.method == 'POST':
        EmployeeService.update_employee(id, request.form)
        return redirect(url_for('employee.list_employees'))
    employee = EmployeeService.get_employee_by_id(id)
    offices = Office.query.all()
    return render_template('edit_employee.html', employee=employee, offices=offices)

@employee_bp.route('/employees/delete/<int:id>', methods=['POST'])
def delete_employee(id):
    EmployeeService.delete_employee(id)
    return redirect(url_for('employee.list_employees'))