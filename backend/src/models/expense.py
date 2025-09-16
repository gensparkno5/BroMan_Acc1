from src.models.user import db
from datetime import datetime

class Expense(db.Model):
    __tablename__ = 'expenses'
    
    id = db.Column(db.Integer, primary_key=True)
    expense_code = db.Column(db.String(20), unique=True, nullable=False)
    category = db.Column(db.String(50), nullable=False)  # marketing, office, utilities, travel, etc.
    description = db.Column(db.Text, nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    expense_date = db.Column(db.Date, nullable=False)
    vendor = db.Column(db.String(100))
    receipt_number = db.Column(db.String(50))
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'))  # إذا كان المصروف مرتبط بعقار معين
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.id'))  # الموظف المسؤول
    account_id = db.Column(db.Integer, db.ForeignKey('accounts.id'))
    status = db.Column(db.String(20), default='pending')  # pending, approved, paid
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    creator = db.relationship('User', backref='expenses')

    def __repr__(self):
        return f'<Expense {self.expense_code}>'

    def to_dict(self):
        return {
            'id': self.id,
            'expense_code': self.expense_code,
            'category': self.category,
            'description': self.description,
            'amount': float(self.amount) if self.amount else None,
            'expense_date': self.expense_date.isoformat() if self.expense_date else None,
            'vendor': self.vendor,
            'receipt_number': self.receipt_number,
            'property_id': self.property_id,
            'employee_id': self.employee_id,
            'account_id': self.account_id,
            'status': self.status,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'property': self.property.to_dict() if self.property else None,
            'employee': self.employee.to_dict() if self.employee else None,
            'account': self.account.to_dict() if self.account else None,
            'creator': self.creator.to_dict() if self.creator else None
        }

