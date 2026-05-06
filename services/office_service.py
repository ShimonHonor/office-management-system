from models import Office, Employee, db

class OfficeService:
    @staticmethod
    def get_all_offices(filter_type=None):
        offices = Office.query.all()
        for office in offices:
            office.current_count = len(office.employees)
            office.over_capacity = office.current_count > office.capacity
            office.has_space = office.current_count < office.capacity
        
        if filter_type == "empty":
            return [o for o in offices if o.current_count == 0]
        if filter_type == "available":
            return [o for o in offices if o.has_space]
        if filter_type == "over_capacity":
            return [o for o in offices if o.over_capacity]
            
        return offices

    @staticmethod
    def get_office_by_id(office_id):
        return Office.query.get(office_id)

    @staticmethod
    def add_office(data):
        new_office = Office(
            floor=int(data['floor']), 
            room_number=int(data['room_number']), 
            capacity=int(data['capacity'])
        )
        db.session.add(new_office)
        db.session.commit()

    @staticmethod
    def update_office(office_id, data):
        office = Office.query.get(office_id)
        if office:
            office.floor = int(data['floor'])
            office.room_number = int(data['room_number'])
            office.capacity = int(data['capacity'])
            db.session.commit()

    @staticmethod
    def delete_office(office_id):
        office = Office.query.get(office_id)
        if office:
            for emp in office.employees:
                emp.office_id = None
            db.session.delete(office)
            db.session.commit()

    @staticmethod
    def assign_employees_to_office(office_id, employee_ids):
        office = Office.query.get(office_id)
        if office:
            for emp_id in employee_ids:
                emp = Employee.query.get(emp_id)
                if emp:
                    emp.office_id = office_id
            db.session.commit()