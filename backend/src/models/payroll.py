from src.models.user import db
from datetime import datetime

class Payroll(db.Model):
    __tablename__ = 'payroll'
    
    id = db.Column(db.Integer, primary_key=True)
    payroll_code = db.Column(db.String(20), unique=True, nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.id'), nullable=False)
    pay_period_start = db.Column(db.Date, nullable=False)
    pay_period_end = db.Column(db.Date, nullable=False)
    basic_salary = db.Column(db.Numeric(10, 2), nullable=False)
    commissions = db.Column(db.Numeric(10, 2), default=0.00)
    bonuses = db.Column(db.Numeric(10, 2), default=0.00)
    deductions = db.Column(db.Numeric(10, 2), default=0.00)
    gross_pay = db.Column(db.Numeric(10, 2), nullable=False)
    tax_deduction = db.Column(db.Numeric(10, 2), default=0.00)
    net_pay = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(20), default='draft')  # draft, approved, paid
    payment_date = db.Column(db.Date)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    creator = db.relationship('User', backref='payroll_records')

    def __repr__(self):
        return f'<Payroll {self.payroll_code}>'

    def to_dict(self):
        return {
            'id': self.id,
            'payroll_code': self.payroll_code,
            'employee_id': self.employee_id,
            'pay_period_start': self.pay_period_start.isoformat() if self.pay_period_start else None,
            'pay_period_end': self.pay_period_end.isoformat() if self.pay_period_end else None,
            'basic_salary': float(self.basic_salary) if self.basic_salary else None,
            'commissions': float(self.commissions) if self.commissions else 0.00,
            'bonuses': float(self.bonuses) if self.bonuses else 0.00,
            'deductions': float(self.deductions) if self.deductions else 0.00,
            'gross_pay': float(self.gross_pay) if self.gross_pay else None,
            'tax_deduction': float(self.tax_deduction) if self.tax_deduction else 0.00,
            'net_pay': float(self.net_pay) if self.net_pay else None,
            'status': self.status,
            'payment_date': self.payment_date.isoformat() if self.payment_date else None,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'employee': self.employee.to_dict() if self.employee else None,
            'creator': self.creator.to_dict() if self.creator else None
        }

