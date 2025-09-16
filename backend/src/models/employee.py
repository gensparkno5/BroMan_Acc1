from src.models.user import db
from datetime import datetime

class Employee(db.Model):
    __tablename__ = 'employees'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    employee_code = db.Column(db.String(20), unique=True, nullable=False)
    department = db.Column(db.String(50))
    position = db.Column(db.String(50))
    hire_date = db.Column(db.Date, nullable=False)
    salary = db.Column(db.Numeric(10, 2))
    commission_rate = db.Column(db.Numeric(5, 2), default=0.00)  # نسبة العمولة
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    properties = db.relationship('Property', backref='assigned_agent', lazy=True)
    clients = db.relationship('Client', backref='assigned_agent', lazy=True)
    transactions = db.relationship('Transaction', backref='agent', lazy=True)
    commissions = db.relationship('Commission', backref='employee', lazy=True)
    expenses = db.relationship('Expense', backref='employee', lazy=True)
    payroll_records = db.relationship('Payroll', backref='employee', lazy=True)

    def __repr__(self):
        return f'<Employee {self.employee_code}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'employee_code': self.employee_code,
            'department': self.department,
            'position': self.position,
            'hire_date': self.hire_date.isoformat() if self.hire_date else None,
            'salary': float(self.salary) if self.salary else None,
            'commission_rate': float(self.commission_rate) if self.commission_rate else None,
            'phone': self.phone,
            'address': self.address,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'user': self.user.to_dict() if self.user else None
        }

