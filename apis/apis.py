from flask import request, jsonify,Blueprint
from datetime import datetime
from database.models.table_models import Task
from database.config import db
task_bp = Blueprint('task_bp', __name__)

@task_bp.route('/add_tasks', methods=['POST'])
def add_tasks():

    data = request.get_json()

    #? Check if data is present.
    if not data:
        return jsonify({'error': 'Invalid input'}), 400

    #? Check for required fields.
    for i in ['title','due_date']:
        if i not in data:
            return jsonify({'error': f'{i} is required'}), 400


    try:
        due_date = datetime.fromisoformat(data['due_date'])
    except ValueError:
        return jsonify({'error': 'Invalid due_date format. Use ISO format (e.g., 2025-11-12T10:00:00)'}), 400
        
    
    #? Creating a new task.
    new_task = Task(
        title=data['title'],
        description=data.get('description', 'Not Defined'),
        priority=data.get('priority', 'medium'),
        due_date=due_date
    )

    #? Saving the new task to the database.
    db.session.add(new_task)
    db.session.commit()
    return jsonify({
        "message": "Task created successfully",
        "task_id": new_task.id
    }), 201


@task_bp.route('/get_tasks', methods=['GET'])
def tasks():
    task_id = request.args.get('id')
    status = request.args.get('status')
    priority = request.args.get('priority')
    title = request.args.get('title')
    
    query = Task.query
    
    if task_id:
        query = query.filter_by(id=task_id)
    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)
    if title:
        query = query.filter(Task.title.ilike(f'%{title}%'))  # Case-insensitive partial match
    
    tasks = query.all()
    return jsonify([t.to_dict() for t in tasks])



@task_bp.route('/update_tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()
    if 'title' in data:
        task.title = data['title']
    if 'description' in data:
        task.description = data['description']
    if 'status' in data:
        if data['status'] not in ['pending', 'completed', 'in process']:
            return jsonify({'error': 'Invalid status'}), 400
        task.status = data['status']
    if 'priority' in data:
        if data['priority'] not in ['low', 'medium', 'high']:
            return jsonify({'error': 'Invalid priority'}), 400
        task.priority = data['priority']
    if 'due_date' in data:
        try:
            task.due_date = datetime.fromisoformat(data['due_date']) if data['due_date'] else None
        except ValueError:
            return jsonify({'error': 'Invalid due_date format'}), 400
    db.session.commit()
    return jsonify(task.to_dict())
    

@task_bp.route('/rm_tasks', methods=['DELETE'])
def delete_task():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Invalid input'}), 400
    
    ids = data.get('ids')
    if not ids or not isinstance(ids, list):
        return jsonify({'error': 'ids must be a list of integers'}), 400
    
    #? Filtering valid IDs if any non-integer values are present then returing error message.
    valid_ids = [int(id) for id in ids if isinstance(id, int) or (isinstance(id, str) and id.isdigit())]
    if not valid_ids:
        return jsonify({'error': 'No valid IDs provided'}), 400
    
    #? Deleting tasks
    Task.query.filter(Task.id.in_(valid_ids)).delete()
    db.session.commit()

    return jsonify({'message': 'Tasks deleted successfully'})