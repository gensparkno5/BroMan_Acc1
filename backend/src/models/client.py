from src.models.user import db
from datetime import datetime

class Client(db.Model):
    __tablename__ = 'clients'
    
    id = db.Column(db.Integer, primary_key=True)
    client_code = db.Column(db.String(20), unique=True, nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text)
    client_type = db.Column(db.String(20), nullable=False)  # buyer, seller, tenant, landlord
    notes = db.Column(db.Text)
    assigned_agent_id = db.Column(db.Integer, db.ForeignKey('employees.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    transactions = db.relationship('Transaction', backref='client', lazy=True)
    invoices = db.relationship('Invoice', backref='client', lazy=True)

    def __repr__(self):
        return f'<Client {self.client_code}>'

    def to_dict(self):
        return {
            'id': self.id,
            'client_code': self.client_code,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'full_name': f"{self.first_name} {self.last_name}",
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'client_type': self.client_type,
            'notes': self.notes,
            'assigned_agent_id': self.assigned_agent_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'assigned_agent': self.assigned_agent.to_dict() if self.assigned_agent else None
        }

