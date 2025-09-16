from flask import Blueprint, jsonify, request
from src.models.user import db
from src.models.employee import Employee
from src.models.user import User
from datetime import datetime, date

employee_bp = Blueprint('employee', __name__)

@employee_bp.route('/employees', methods=['GET'])
def get_employees():
    employees = Employee.query.all()
    return jsonify([employee.to_dict() for employee in employees])

@employee_bp.route('/employees', methods=['POST'])
def create_employee():
    data = request.json
    
    # التحقق من وجود البيانات المطلوبة
    required_fields = ['user_id', 'employee_code', 'hire_date']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    # التحقق من وجود المستخدم
    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    # التحقق من عدم وجود موظف بنفس الكود
    if Employee.query.filter_by(employee_code=data['employee_code']).first():
        return jsonify({'error': 'Employee code already exists'}), 400
    
    # التحقق من عدم وجود موظف مرتبط بنفس المستخدم
    if Employee.query.filter_by(user_id=data['user_id']).first():
        return jsonify({'error': 'Employee already exists for this user'}), 400
    
    # تحويل تاريخ التوظيف
    try:
        hire_date = datetime.strptime(data['hire_date'], '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'error': 'Invalid hire_date format. Use YYYY-MM-DD'}), 400
    
    employee = Employee(
        user_id=data['user_id'],
        employee_code=data['employee_code'],
        department=data.get('department'),
        position=data.get('position'),
        hire_date=hire_date,
        salary=data.get('salary'),
        commission_rate=data.get('commission_rate', 0.00),
        phone=data.get('phone'),
        address=data.get('address')
    )
    
    db.session.add(employee)
    db.session.commit()
    return jsonify(employee.to_dict()), 201

@employee_bp.route('/employees/<int:employee_id>', methods=['GET'])
def get_employee(employee_id):
    employee = Employee.query.get_or_404(employee_id)
    return jsonify(employee.to_dict())

@employee_bp.route('/employees/<int:employee_id>', methods=['PUT'])
def update_employee(employee_id):
    employee = Employee.query.get_or_404(employee_id)
    data = request.json
    
    # التحقق من عدم تكرار كود الموظف
    if 'employee_code' in data and data['employee_code'] != employee.employee_code:
        if Employee.query.filter_by(employee_code=data['employee_code']).first():
            return jsonify({'error': 'Employee code already exists'}), 400
        employee.employee_code = data['employee_code']
    
    # تحديث تاريخ التوظيف إذا تم توفيره
    if 'hire_date' in data:
        try:
            employee.hire_date = datetime.strptime(data['hire_date'], '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'error': 'Invalid hire_date format. Use YYYY-MM-DD'}), 400
    
    # تحديث باقي الحقول
    employee.department = data.get('department', employee.department)
    employee.position = data.get('position', employee.position)
    employee.salary = data.get('salary', employee.salary)
    employee.commission_rate = data.get('commission_rate', employee.commission_rate)
    employee.phone = data.get('phone', employee.phone)
    employee.address = data.get('address', employee.address)
    employee.is_active = data.get('is_active', employee.is_active)
    
    employee.updated_at = datetime.utcnow()
    db.session.commit()
    return jsonify(employee.to_dict())

@employee_bp.route('/employees/<int:employee_id>', methods=['DELETE'])
def delete_employee(employee_id):
    employee = Employee.query.get_or_404(employee_id)
    db.session.delete(employee)
    db.session.commit()
    return '', 204

@employee_bp.route('/employees/by-user/<int:user_id>', methods=['GET'])
def get_employee_by_user(user_id):
    employee = Employee.query.filter_by(user_id=user_id).first()
    if not employee:
        return jsonify({'error': 'Employee not found for this user'}), 404
    return jsonify(employee.to_dict())

@employee_bp.route('/employees/active', methods=['GET'])
def get_active_employees():
    employees = Employee.query.filter_by(is_active=True).all()
    return jsonify([employee.to_dict() for employee in employees])

