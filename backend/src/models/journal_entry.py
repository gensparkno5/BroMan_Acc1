from src.models.user import db
from datetime import datetime

class JournalEntry(db.Model):
    __tablename__ = 'journal_entries'
    
    id = db.Column(db.Integer, primary_key=True)
    entry_number = db.Column(db.String(20), unique=True, nullable=False)
    entry_date = db.Column(db.Date, nullable=False)
    description = db.Column(db.Text, nullable=False)
    reference_type = db.Column(db.String(50))  # transaction, expense, payroll, etc.
    reference_id = db.Column(db.Integer)
    total_debit = db.Column(db.Numeric(12, 2), nullable=False)
    total_credit = db.Column(db.Numeric(12, 2), nullable=False)
    status = db.Column(db.String(20), default='draft')  # draft, posted, reversed
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    details = db.relationship('JournalEntryDetail', backref='journal_entry', lazy=True, cascade='all, delete-orphan')
    creator = db.relationship('User', backref='journal_entries')

    def __repr__(self):
        return f'<JournalEntry {self.entry_number}>'

    def to_dict(self):
        return {
            'id': self.id,
            'entry_number': self.entry_number,
            'entry_date': self.entry_date.isoformat() if self.entry_date else None,
            'description': self.description,
            'reference_type': self.reference_type,
            'reference_id': self.reference_id,
            'total_debit': float(self.total_debit) if self.total_debit else 0.00,
            'total_credit': float(self.total_credit) if self.total_credit else 0.00,
            'status': self.status,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'creator': self.creator.to_dict() if self.creator else None,
            'details': [detail.to_dict() for detail in self.details]
        }

class JournalEntryDetail(db.Model):
    __tablename__ = 'journal_entry_details'
    
    id = db.Column(db.Integer, primary_key=True)
    journal_entry_id = db.Column(db.Integer, db.ForeignKey('journal_entries.id'), nullable=False)
    account_id = db.Column(db.Integer, db.ForeignKey('accounts.id'), nullable=False)
    debit_amount = db.Column(db.Numeric(12, 2), default=0.00)
    credit_amount = db.Column(db.Numeric(12, 2), default=0.00)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<JournalEntryDetail {self.id}>'

    def to_dict(self):
        return {
            'id': self.id,
            'journal_entry_id': self.journal_entry_id,
            'account_id': self.account_id,
            'debit_amount': float(self.debit_amount) if self.debit_amount else 0.00,
            'credit_amount': float(self.credit_amount) if self.credit_amount else 0.00,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'account': self.account.to_dict() if self.account else None
        }

