from src.models.user import db
from datetime import datetime

class Commission(db.Model):
    __tablename__ = 'commissions'
    
    id = db.Column(db.Integer, primary_key=True)
    commission_code = db.Column(db.String(20), unique=True, nullable=False)
    transaction_id = db.Column(db.Integer, db.ForeignKey('transactions.id'), nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.id'), nullable=False)
    commission_type = db.Column(db.String(20), nullable=False)  # percentage, fixed
    commission_rate = db.Column(db.Numeric(5, 2))
    commission_amount = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(20), default='pending')  # pending, approved, paid
    payment_date = db.Column(db.Date)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Commission {self.commission_code}>'

    def to_dict(self):
        return {
            'id': self.id,
            'commission_code': self.commission_code,
            'transaction_id': self.transaction_id,
            'employee_id': self.employee_id,
            'commission_type': self.commission_type,
            'commission_rate': float(self.commission_rate) if self.commission_rate else None,
            'commission_amount': float(self.commission_amount) if self.commission_amount else None,
            'status': self.status,
            'payment_date': self.payment_date.isoformat() if self.payment_date else None,
            'notes': self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'transaction': self.transaction.to_dict() if self.transaction else None,
            'employee': self.employee.to_dict() if self.employee else None
        }

