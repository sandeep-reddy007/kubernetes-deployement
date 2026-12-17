
from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-service"),
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="employee_db"
    )

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Python Backend is running!"
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})

@app.route("/employees", methods=["GET"])
def get_employees():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM employees")
        employees = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(employees)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/employees", methods=["POST"])
def add_employee():
    try:
        data = request.get_json()

        name = data["name"]
        role = data["role"]

        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO employees (name, role)
            VALUES (%s, %s)
        """

        cursor.execute(query, (name, role))
        connection.commit()

        employee_id = cursor.lastrowid

        cursor.close()
        connection.close()

        return jsonify({
            "message": "Employee added successfully",
            "id": employee_id
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
