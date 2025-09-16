from src.models.user import db
from datetime import datetime

class Account(db.Model):
    __tablename__ = 'accounts'
    
    id = db.Column(db.Integer, primary_key=True)
    account_code = db.Column(db.String(20), unique=True, nullable=False)
    account_name = db.Column(db.String(100), nullable=False)
    account_type = db.Column(db.String(50), nullable=False)  # asset, liability, equity, revenue, expense
    parent_account_id = db.Column(db.Integer, db.ForeignKey('accounts.id'))
    balance = db.Column(db.Numeric(12, 2), default=0.00)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Self-referential relationship for parent-child accounts
    children = db.relationship('Account', backref=db.backref('parent', remote_side=[id]))
    
    # Relationships
    journal_entry_details = db.relationship('JournalEntryDetail', backref='account', lazy=True)
    expenses = db.relationship('Expense', backref='account', lazy=True)

    def __repr__(self):
        return f'<Account {self.account_code}: {self.account_name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'account_code': self.account_code,
            'account_name': self.account_name,
            'account_type': self.account_type,
            'parent_account_id': self.parent_account_id,
            'balance': float(self.balance) if self.balance else 0.00,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'parent': self.parent.to_dict() if self.parent else None
        }

