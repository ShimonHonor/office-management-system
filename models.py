from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Office(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    floor = db.Column(db.Integer, nullable=False)
    room_number = db.Column(db.Integer, nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    employees = db.relationship('Employee', backref='office', lazy=True)

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    salary = db.Column(db.Integer, nullable=False)
    hire_date = db.Column(db.Date, nullable=False)
    office_id = db.Column(db.Integer, db.ForeignKey('office.id'), nullable=True)