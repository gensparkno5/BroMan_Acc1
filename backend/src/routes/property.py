from flask import Blueprint, jsonify, request
from src.models.user import db
from src.models.property import Property
from src.models.employee import Employee
from datetime import datetime

property_bp = Blueprint('property', __name__)

@property_bp.route('/properties', methods=['GET'])
def get_properties():
    # إمكانية التصفية حسب الحالة أو النوع
    status = request.args.get('status')
    property_type = request.args.get('type')
    agent_id = request.args.get('agent_id')
    
    query = Property.query
    
    if status:
        query = query.filter_by(status=status)
    if property_type:
        query = query.filter_by(property_type=property_type)
    if agent_id:
        query = query.filter_by(assigned_agent_id=agent_id)
    
    properties = query.all()
    return jsonify([property.to_dict() for property in properties])

@property_bp.route('/properties', methods=['POST'])
def create_property():
    data = request.json
    
    # التحقق من وجود البيانات المطلوبة
    required_fields = ['property_code', 'title', 'property_type', 'address', 'price']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    # التحقق من عدم وجود عقار بنفس الكود
    if Property.query.filter_by(property_code=data['property_code']).first():
        return jsonify({'error': 'Property code already exists'}), 400
    
    # التحقق من وجود الوكيل المسؤول إذا تم تحديده
    if 'assigned_agent_id' in data and data['assigned_agent_id']:
        agent = Employee.query.get(data['assigned_agent_id'])
        if not agent:
            return jsonify({'error': 'Assigned agent not found'}), 404
    
    property = Property(
        property_code=data['property_code'],
        title=data['title'],
        description=data.get('description'),
        property_type=data['property_type'],
        address=data['address'],
        area=data.get('area'),
        price=data['price'],
        status=data.get('status', 'available'),
        owner_name=data.get('owner_name'),
        owner_phone=data.get('owner_phone'),
        owner_email=data.get('owner_email'),
        assigned_agent_id=data.get('assigned_agent_id')
    )
    
    db.session.add(property)
    db.session.commit()
    return jsonify(property.to_dict()), 201

@property_bp.route('/properties/<int:property_id>', methods=['GET'])
def get_property(property_id):
    property = Property.query.get_or_404(property_id)
    return jsonify(property.to_dict())

@property_bp.route('/properties/<int:property_id>', methods=['PUT'])
def update_property(property_id):
    property = Property.query.get_or_404(property_id)
    data = request.json
    
    # التحقق من عدم تكرار كود العقار
    if 'property_code' in data and data['property_code'] != property.property_code:
        if Property.query.filter_by(property_code=data['property_code']).first():
            return jsonify({'error': 'Property code already exists'}), 400
        property.property_code = data['property_code']
    
    # التحقق من وجود الوكيل المسؤول إذا تم تحديده
    if 'assigned_agent_id' in data and data['assigned_agent_id']:
        agent = Employee.query.get(data['assigned_agent_id'])
        if not agent:
            return jsonify({'error': 'Assigned agent not found'}), 404
    
    # تحديث باقي الحقول
    property.title = data.get('title', property.title)
    property.description = data.get('description', property.description)
    property.property_type = data.get('property_type', property.property_type)
    property.address = data.get('address', property.address)
    property.area = data.get('area', property.area)
    property.price = data.get('price', property.price)
    property.status = data.get('status', property.status)
    property.owner_name = data.get('owner_name', property.owner_name)
    property.owner_phone = data.get('owner_phone', property.owner_phone)
    property.owner_email = data.get('owner_email', property.owner_email)
    property.assigned_agent_id = data.get('assigned_agent_id', property.assigned_agent_id)
    
    property.updated_at = datetime.utcnow()
    db.session.commit()
    return jsonify(property.to_dict())

@property_bp.route('/properties/<int:property_id>', methods=['DELETE'])
def delete_property(property_id):
    property = Property.query.get_or_404(property_id)
    db.session.delete(property)
    db.session.commit()
    return '', 204

@property_bp.route('/properties/available', methods=['GET'])
def get_available_properties():
    properties = Property.query.filter_by(status='available').all()
    return jsonify([property.to_dict() for property in properties])

@property_bp.route('/properties/by-agent/<int:agent_id>', methods=['GET'])
def get_properties_by_agent(agent_id):
    properties = Property.query.filter_by(assigned_agent_id=agent_id).all()
    return jsonify([property.to_dict() for property in properties])

@property_bp.route('/properties/types', methods=['GET'])
def get_property_types():
    # إرجاع قائمة بأنواع العقارات المتاحة
    types = db.session.query(Property.property_type).distinct().all()
    return jsonify([type[0] for type in types])

@property_bp.route('/properties/statuses', methods=['GET'])
def get_property_statuses():
    # إرجاع قائمة بحالات العقارات المتاحة
    statuses = ['available', 'sold', 'rented', 'reserved']
    return jsonify(statuses)

