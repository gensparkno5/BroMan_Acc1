from flask import Blueprint, jsonify, request
from src.models.user import db
from src.models.client import Client
from src.models.employee import Employee
from datetime import datetime

client_bp = Blueprint('client', __name__)

@client_bp.route('/clients', methods=['GET'])
def get_clients():
    # إمكانية التصفية حسب نوع العميل أو الوكيل المسؤول
    client_type = request.args.get('type')
    agent_id = request.args.get('agent_id')
    
    query = Client.query
    
    if client_type:
        query = query.filter_by(client_type=client_type)
    if agent_id:
        query = query.filter_by(assigned_agent_id=agent_id)
    
    clients = query.all()
    return jsonify([client.to_dict() for client in clients])

@client_bp.route('/clients', methods=['POST'])
def create_client():
    data = request.json
    
    # التحقق من وجود البيانات المطلوبة
    required_fields = ['client_code', 'first_name', 'last_name', 'phone', 'client_type']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    # التحقق من عدم وجود عميل بنفس الكود
    if Client.query.filter_by(client_code=data['client_code']).first():
        return jsonify({'error': 'Client code already exists'}), 400
    
    # التحقق من صحة نوع العميل
    valid_client_types = ['buyer', 'seller', 'tenant', 'landlord']
    if data['client_type'] not in valid_client_types:
        return jsonify({'error': f'Invalid client_type. Must be one of: {valid_client_types}'}), 400
    
    # التحقق من وجود الوكيل المسؤول إذا تم تحديده
    if 'assigned_agent_id' in data and data['assigned_agent_id']:
        agent = Employee.query.get(data['assigned_agent_id'])
        if not agent:
            return jsonify({'error': 'Assigned agent not found'}), 404
    
    client = Client(
        client_code=data['client_code'],
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data.get('email'),
        phone=data['phone'],
        address=data.get('address'),
        client_type=data['client_type'],
        notes=data.get('notes'),
        assigned_agent_id=data.get('assigned_agent_id')
    )
    
    db.session.add(client)
    db.session.commit()
    return jsonify(client.to_dict()), 201

@client_bp.route('/clients/<int:client_id>', methods=['GET'])
def get_client(client_id):
    client = Client.query.get_or_404(client_id)
    return jsonify(client.to_dict())

@client_bp.route('/clients/<int:client_id>', methods=['PUT'])
def update_client(client_id):
    client = Client.query.get_or_404(client_id)
    data = request.json
    
    # التحقق من عدم تكرار كود العميل
    if 'client_code' in data and data['client_code'] != client.client_code:
        if Client.query.filter_by(client_code=data['client_code']).first():
            return jsonify({'error': 'Client code already exists'}), 400
        client.client_code = data['client_code']
    
    # التحقق من صحة نوع العميل
    if 'client_type' in data:
        valid_client_types = ['buyer', 'seller', 'tenant', 'landlord']
        if data['client_type'] not in valid_client_types:
            return jsonify({'error': f'Invalid client_type. Must be one of: {valid_client_types}'}), 400
    
    # التحقق من وجود الوكيل المسؤول إذا تم تحديده
    if 'assigned_agent_id' in data and data['assigned_agent_id']:
        agent = Employee.query.get(data['assigned_agent_id'])
        if not agent:
            return jsonify({'error': 'Assigned agent not found'}), 404
    
    # تحديث باقي الحقول
    client.first_name = data.get('first_name', client.first_name)
    client.last_name = data.get('last_name', client.last_name)
    client.email = data.get('email', client.email)
    client.phone = data.get('phone', client.phone)
    client.address = data.get('address', client.address)
    client.client_type = data.get('client_type', client.client_type)
    client.notes = data.get('notes', client.notes)
    client.assigned_agent_id = data.get('assigned_agent_id', client.assigned_agent_id)
    
    client.updated_at = datetime.utcnow()
    db.session.commit()
    return jsonify(client.to_dict())

@client_bp.route('/clients/<int:client_id>', methods=['DELETE'])
def delete_client(client_id):
    client = Client.query.get_or_404(client_id)
    db.session.delete(client)
    db.session.commit()
    return '', 204

@client_bp.route('/clients/by-agent/<int:agent_id>', methods=['GET'])
def get_clients_by_agent(agent_id):
    clients = Client.query.filter_by(assigned_agent_id=agent_id).all()
    return jsonify([client.to_dict() for client in clients])

@client_bp.route('/clients/by-type/<string:client_type>', methods=['GET'])
def get_clients_by_type(client_type):
    valid_client_types = ['buyer', 'seller', 'tenant', 'landlord']
    if client_type not in valid_client_types:
        return jsonify({'error': f'Invalid client_type. Must be one of: {valid_client_types}'}), 400
    
    clients = Client.query.filter_by(client_type=client_type).all()
    return jsonify([client.to_dict() for client in clients])

@client_bp.route('/clients/types', methods=['GET'])
def get_client_types():
    # إرجاع قائمة بأنواع العملاء المتاحة
    client_types = ['buyer', 'seller', 'tenant', 'landlord']
    return jsonify(client_types)

@client_bp.route('/clients/search', methods=['GET'])
def search_clients():
    # البحث في العملاء بالاسم أو الهاتف أو البريد الإلكتروني
    query = request.args.get('q', '').strip()
    if not query:
        return jsonify({'error': 'Search query is required'}), 400
    
    clients = Client.query.filter(
        db.or_(
            Client.first_name.ilike(f'%{query}%'),
            Client.last_name.ilike(f'%{query}%'),
            Client.phone.ilike(f'%{query}%'),
            Client.email.ilike(f'%{query}%')
        )
    ).all()
    
    return jsonify([client.to_dict() for client in clients])

