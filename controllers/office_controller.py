from flask import Blueprint, render_template, request, redirect, url_for
from services.office_service import OfficeService

office_bp = Blueprint('office', __name__)

@office_bp.route('/')
@office_bp.route('/offices')
def list_offices():
    filter_type = request.args.get('filter')
    offices = OfficeService.get_all_offices(filter_type)
    return render_template('offices.html', offices=offices)

@office_bp.route('/offices/add', methods=['GET', 'POST'])
def add_office():
    if request.method == 'POST':
        OfficeService.add_office(request.form)
        return redirect(url_for('office.list_offices'))
    return render_template('add_office.html')

@office_bp.route('/offices/edit/<int:id>', methods=['GET', 'POST'])
def edit_office(id):
    if request.method == 'POST':
        OfficeService.update_office(id, request.form)
        return redirect(url_for('office.list_offices'))
    
    office = OfficeService.get_office_by_id(id)
    return render_template('edit_office.html', office=office)

@office_bp.route('/offices/delete/<int:id>', methods=['POST'])
def delete_office(id):
    OfficeService.delete_office(id)
    return redirect(url_for('office.list_offices'))

@office_bp.route('/offices/<int:id>/employees')
def office_employees(id):
    office = OfficeService.get_office_by_id(id)
    # The 'employees' list is accessed directly via the model relationship
    return render_template('office_detail.html', office=office)