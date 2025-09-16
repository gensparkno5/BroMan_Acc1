from src.models.user import db
from datetime import datetime

class Transaction(db.Model):
    __tablename__ = 'transactions'
    
    id = db.Column(db.Integer, primary_key=True)
    transaction_code = db.Column(db.String(20), unique=True, nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    agent_id = db.Column(db.Integer, db.ForeignKey('employees.id'), nullable=False)
    transaction_type = db.Column(db.String(20), nullable=False)  # sale, rent, lease
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    commission_amount = db.Column(db.Numeric(10, 2))
    transaction_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), default='pending')  # pending, completed, cancelled
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    commissions = db.relationship('Commission', backref='transaction', lazy=True)
    invoices = db.relationship('Invoice', backref='transaction', lazy=True)

    def __repr__(self):
        return f'<Transaction {self.transaction_code}>'

    def to_dict(self):
        return {
            'id': self.id,
            'transaction_code': self.transaction_code,
            'property_id': self.property_id,
            'client_id': self.client_id,
            'agent_id': self.agent_id,
            'transaction_type': self.transaction_type,
            'amount': float(self.amount) if self.amount else None,
            'commission_amount': float(self.commission_amount) if self.commission_amount else None,
            'transaction_date': self.transaction_date.isoformat() if self.transaction_date else None,
            'status': self.status,
            'notes': self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'property': self.property.to_dict() if self.property else None,
            'client': self.client.to_dict() if self.client else None,
            'agent': self.agent.to_dict() if self.agent else None
        }

