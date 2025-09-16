from flask import Blueprint, jsonify, request
from src.models.user import db
from src.models.transaction import Transaction
from src.models.property import Property
from src.models.client import Client
from src.models.employee import Employee
from datetime import datetime

transaction_bp = Blueprint('transaction', __name__)

@transaction_bp.route('/transactions', methods=['GET'])
def get_transactions():
    # إمكانية التصفية حسب الحالة أو النوع أو الوكيل
    status = request.args.get('status')
    transaction_type = request.args.get('type')
    agent_id = request.args.get('agent_id')
    property_id = request.args.get('property_id')
    client_id = request.args.get('client_id')
    
    query = Transaction.query
    
    if status:
        query = query.filter_by(status=status)
    if transaction_type:
        query = query.filter_by(transaction_type=transaction_type)
    if agent_id:
        query = query.filter_by(agent_id=agent_id)
    if property_id:
        query = query.filter_by(property_id=property_id)
    if client_id:
        query = query.filter_by(client_id=client_id)
    
    transactions = query.order_by(Transaction.transaction_date.desc()).all()
    return jsonify([transaction.to_dict() for transaction in transactions])

@transaction_bp.route('/transactions', methods=['POST'])
def create_transaction():
    data = request.json
    
    # التحقق من وجود البيانات المطلوبة
    required_fields = ['transaction_code', 'property_id', 'client_id', 'agent_id', 'transaction_type', 'amount', 'transaction_date']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    # التحقق من عدم وجود معاملة بنفس الكود
    if Transaction.query.filter_by(transaction_code=data['transaction_code']).first():
        return jsonify({'error': 'Transaction code already exists'}), 400
    
    # التحقق من صحة نوع المعاملة
    valid_transaction_types = ['sale', 'rent', 'lease']
    if data['transaction_type'] not in valid_transaction_types:
        return jsonify({'error': f'Invalid transaction_type. Must be one of: {valid_transaction_types}'}), 400
    
    # التحقق من وجود العقار
    property = Property.query.get(data['property_id'])
    if not property:
        return jsonify({'error': 'Property not found'}), 404
    
    # التحقق من وجود العميل
    client = Client.query.get(data['client_id'])
    if not client:
        return jsonify({'error': 'Client not found'}), 404
    
    # التحقق من وجود الوكيل
    agent = Employee.query.get(data['agent_id'])
    if not agent:
        return jsonify({'error': 'Agent not found'}), 404
    
    # تحويل تاريخ المعاملة
    try:
        transaction_date = datetime.strptime(data['transaction_date'], '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'error': 'Invalid transaction_date format. Use YYYY-MM-DD'}), 400
    
    # حساب العمولة إذا لم يتم تحديدها
    commission_amount = data.get('commission_amount')
    if not commission_amount and agent.commission_rate:
        commission_amount = float(data['amount']) * float(agent.commission_rate) / 100
    
    transaction = Transaction(
        transaction_code=data['transaction_code'],
        property_id=data['property_id'],
        client_id=data['client_id'],
        agent_id=data['agent_id'],
        transaction_type=data['transaction_type'],
        amount=data['amount'],
        commission_amount=commission_amount,
        transaction_date=transaction_date,
        status=data.get('status', 'pending'),
        notes=data.get('notes')
    )
    
    db.session.add(transaction)
    db.session.commit()
    return jsonify(transaction.to_dict()), 201

@transaction_bp.route('/transactions/<int:transaction_id>', methods=['GET'])
def get_transaction(transaction_id):
    transaction = Transaction.query.get_or_404(transaction_id)
    return jsonify(transaction.to_dict())

@transaction_bp.route('/transactions/<int:transaction_id>', methods=['PUT'])
def update_transaction(transaction_id):
    transaction = Transaction.query.get_or_404(transaction_id)
    data = request.json
    
    # التحقق من عدم تكرار كود المعاملة
    if 'transaction_code' in data and data['transaction_code'] != transaction.transaction_code:
        if Transaction.query.filter_by(transaction_code=data['transaction_code']).first():
            return jsonify({'error': 'Transaction code already exists'}), 400
        transaction.transaction_code = data['transaction_code']
    
    # التحقق من صحة نوع المعاملة
    if 'transaction_type' in data:
        valid_transaction_types = ['sale', 'rent', 'lease']
        if data['transaction_type'] not in valid_transaction_types:
            return jsonify({'error': f'Invalid transaction_type. Must be one of: {valid_transaction_types}'}), 400
    
    # التحقق من وجود العقار إذا تم تحديثه
    if 'property_id' in data:
        property = Property.query.get(data['property_id'])
        if not property:
            return jsonify({'error': 'Property not found'}), 404
    
    # التحقق من وجود العميل إذا تم تحديثه
    if 'client_id' in data:
        client = Client.query.get(data['client_id'])
        if not client:
            return jsonify({'error': 'Client not found'}), 404
    
    # التحقق من وجود الوكيل إذا تم تحديثه
    if 'agent_id' in data:
        agent = Employee.query.get(data['agent_id'])
        if not agent:
            return jsonify({'error': 'Agent not found'}), 404
    
    # تحديث تاريخ المعاملة إذا تم توفيره
    if 'transaction_date' in data:
        try:
            transaction.transaction_date = datetime.strptime(data['transaction_date'], '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'error': 'Invalid transaction_date format. Use YYYY-MM-DD'}), 400
    
    # تحديث باقي الحقول
    transaction.property_id = data.get('property_id', transaction.property_id)
    transaction.client_id = data.get('client_id', transaction.client_id)
    transaction.agent_id = data.get('agent_id', transaction.agent_id)
    transaction.transaction_type = data.get('transaction_type', transaction.transaction_type)
    transaction.amount = data.get('amount', transaction.amount)
    transaction.commission_amount = data.get('commission_amount', transaction.commission_amount)
    transaction.status = data.get('status', transaction.status)
    transaction.notes = data.get('notes', transaction.notes)
    
    transaction.updated_at = datetime.utcnow()
    db.session.commit()
    return jsonify(transaction.to_dict())

@transaction_bp.route('/transactions/<int:transaction_id>', methods=['DELETE'])
def delete_transaction(transaction_id):
    transaction = Transaction.query.get_or_404(transaction_id)
    db.session.delete(transaction)
    db.session.commit()
    return '', 204

@transaction_bp.route('/transactions/by-agent/<int:agent_id>', methods=['GET'])
def get_transactions_by_agent(agent_id):
    transactions = Transaction.query.filter_by(agent_id=agent_id).order_by(Transaction.transaction_date.desc()).all()
    return jsonify([transaction.to_dict() for transaction in transactions])

@transaction_bp.route('/transactions/by-property/<int:property_id>', methods=['GET'])
def get_transactions_by_property(property_id):
    transactions = Transaction.query.filter_by(property_id=property_id).order_by(Transaction.transaction_date.desc()).all()
    return jsonify([transaction.to_dict() for transaction in transactions])

@transaction_bp.route('/transactions/by-client/<int:client_id>', methods=['GET'])
def get_transactions_by_client(client_id):
    transactions = Transaction.query.filter_by(client_id=client_id).order_by(Transaction.transaction_date.desc()).all()
    return jsonify([transaction.to_dict() for transaction in transactions])

@transaction_bp.route('/transactions/types', methods=['GET'])
def get_transaction_types():
    # إرجاع قائمة بأنواع المعاملات المتاحة
    transaction_types = ['sale', 'rent', 'lease']
    return jsonify(transaction_types)

@transaction_bp.route('/transactions/statuses', methods=['GET'])
def get_transaction_statuses():
    # إرجاع قائمة بحالات المعاملات المتاحة
    statuses = ['pending', 'completed', 'cancelled']
    return jsonify(statuses)

@transaction_bp.route('/transactions/summary', methods=['GET'])
def get_transactions_summary():
    # ملخص المعاملات
    total_transactions = Transaction.query.count()
    completed_transactions = Transaction.query.filter_by(status='completed').count()
    pending_transactions = Transaction.query.filter_by(status='pending').count()
    
    # إجمالي المبالغ
    total_amount = db.session.query(db.func.sum(Transaction.amount)).filter_by(status='completed').scalar() or 0
    total_commission = db.session.query(db.func.sum(Transaction.commission_amount)).filter_by(status='completed').scalar() or 0
    
    return jsonify({
        'total_transactions': total_transactions,
        'completed_transactions': completed_transactions,
        'pending_transactions': pending_transactions,
        'total_amount': float(total_amount),
        'total_commission': float(total_commission)
    })

