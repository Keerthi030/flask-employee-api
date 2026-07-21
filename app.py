from flask import Flask, jsonify, request
import mysql.connector

app = Flask(__name__)

import os

def get_db_connection():
    db_name = os.environ.get("DB_NAME", "employee_db")
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="#Keerthi07",
        database=db_name
    )

# Route 1: Get all employees
@app.route('/employees', methods=['GET'])
def get_employees():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(employees)

# Route 2: Add a new employee
@app.route('/employees', methods=['POST'])
def add_employee():
    data = request.get_json()
    name = data.get("name")
    role = data.get("role")
    department = data.get("department")

    if not name:
        return jsonify({"error": "Name is required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO employees (name, role, department) VALUES (%s, %s, %s)",
        (name, role, department)
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()

    return jsonify({"id": new_id, "name": name, "role": role, "department": department}), 201

# Route 3: Get a single employee by ID
@app.route('/employees/<int:emp_id>', methods=['GET'])
def get_employee(emp_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM employees WHERE id = %s", (emp_id,))
    employee = cursor.fetchone()
    cursor.close()
    conn.close()

    if employee:
        return jsonify(employee)
    return jsonify({"error": "Employee not found"}), 404

# Route 4: Update an employee
@app.route('/employees/<int:emp_id>', methods=['PUT'])
def update_employee(emp_id):
    data = request.get_json()

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM employees WHERE id = %s", (emp_id,))
    employee = cursor.fetchone()

    if not employee:
        cursor.close()
        conn.close()
        return jsonify({"error": "Employee not found"}), 404

    name = data.get("name", employee["name"])
    role = data.get("role", employee["role"])
    department = data.get("department", employee["department"])

    cursor.execute(
        "UPDATE employees SET name=%s, role=%s, department=%s WHERE id=%s",
        (name, role, department, emp_id)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"id": emp_id, "name": name, "role": role, "department": department})

# Route 5: Delete an employee
@app.route('/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees WHERE id = %s", (emp_id,))
    employee = cursor.fetchone()

    if not employee:
        cursor.close()
        conn.close()
        return jsonify({"error": "Employee not found"}), 404

    cursor.execute("DELETE FROM employees WHERE id = %s", (emp_id,))
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Employee deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True)