from src.models.user import db
from datetime import datetime

class Property(db.Model):
    __tablename__ = 'properties'
    
    id = db.Column(db.Integer, primary_key=True)
    property_code = db.Column(db.String(20), unique=True, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    property_type = db.Column(db.String(50), nullable=False)  # apartment, villa, office, land, etc.
    address = db.Column(db.Text, nullable=False)
    area = db.Column(db.Numeric(10, 2))  # المساحة
    price = db.Column(db.Numeric(12, 2), nullable=False)
    status = db.Column(db.String(20), default='available')  # available, sold, rented, reserved
    owner_name = db.Column(db.String(100))
    owner_phone = db.Column(db.String(20))
    owner_email = db.Column(db.String(100))
    assigned_agent_id = db.Column(db.Integer, db.ForeignKey('employees.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    transactions = db.relationship('Transaction', backref='property', lazy=True)
    expenses = db.relationship('Expense', backref='property', lazy=True)

    def __repr__(self):
        return f'<Property {self.property_code}>'

    def to_dict(self):
        return {
            'id': self.id,
            'property_code': self.property_code,
            'title': self.title,
            'description': self.description,
            'property_type': self.property_type,
            'address': self.address,
            'area': float(self.area) if self.area else None,
            'price': float(self.price) if self.price else None,
            'status': self.status,
            'owner_name': self.owner_name,
            'owner_phone': self.owner_phone,
            'owner_email': self.owner_email,
            'assigned_agent_id': self.assigned_agent_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'assigned_agent': self.assigned_agent.to_dict() if self.assigned_agent else None
        }

