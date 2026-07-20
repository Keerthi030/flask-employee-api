from flask import Flask, jsonify, request

app = Flask(__name__)

# Our "database" for now - just a Python list in memory
employees = []
next_id = 1

# Route 1: Get all employees
@app.route('/employees', methods=['GET'])
def get_employees():
    return jsonify(employees)

# Route 2: Add a new employee
@app.route('/employees', methods=['POST'])
def add_employee():
    global next_id
    data = request.get_json()
    new_employee = {
        "id": next_id,
        "name": data.get("name"),
        "role": data.get("role"),
        "department": data.get("department")
    }
    employees.append(new_employee)
    next_id += 1
    return jsonify(new_employee), 201

# Route 3: Get a single employee by ID
@app.route('/employees/<int:emp_id>', methods=['GET'])
def get_employee(emp_id):
    for emp in employees:
        if emp["id"] == emp_id:
            return jsonify(emp)
    return jsonify({"error": "Employee not found"}), 404

# Route 4: Update an employee
@app.route('/employees/<int:emp_id>', methods=['PUT'])
def update_employee(emp_id):
    data = request.get_json()
    for emp in employees:
        if emp["id"] == emp_id:
            emp["name"] = data.get("name", emp["name"])
            emp["role"] = data.get("role", emp["role"])
            emp["department"] = data.get("department", emp["department"])
            return jsonify(emp)
    return jsonify({"error": "Employee not found"}), 404

# Route 5: Delete an employee
@app.route('/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    for emp in employees:
        if emp["id"] == emp_id:
            employees.remove(emp)
            return jsonify({"message": "Employee deleted"}), 200
    return jsonify({"error": "Employee not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)