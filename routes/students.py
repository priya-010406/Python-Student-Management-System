
from flask import Blueprint, request, jsonify
from database import get_connection
from logger_config import logger
import sqlite3

student_routes = Blueprint("students", __name__)

# GET - View all students
@student_routes.route("/students", methods=["GET"])
def get_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()
    conn.close()

    return jsonify(records)


# POST - Add student
@student_routes.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True) or {}

    required = ["name", "email", "course", "marks"]

    if not all(key in data for key in required):
        return jsonify({"error": "All fields are required"}), 400

    try:
        marks = float(data["marks"])

        if not 0 <= marks <= 100:
            return jsonify({"error": "Marks must be 0-100"}), 400

        conn = get_connection()
        conn.execute(
            "INSERT INTO students (name, email, course, marks) VALUES (?, ?, ?, ?)",
            (data["name"], data["email"], data["course"], marks)
        )
        conn.commit()
        conn.close()

        logger.info("New student added")
        return jsonify({"message": "Student added successfully"}), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid marks"}), 400


# PUT - Update student
@student_routes.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.get_json(silent=True) or {}

    required = ["name", "email", "course", "marks"]

    if not all(key in data for key in required):
        return jsonify({"error": "All fields are required"}), 400

    try:
        marks = float(data["marks"])

        if not 0 <= marks <= 100:
            return jsonify({"error": "Marks must be 0-100"}), 400

        conn = get_connection()
        cursor = conn.execute(
            """UPDATE students
               SET name=?, email=?, course=?, marks=?
               WHERE id=?""",
            (data["name"], data["email"], data["course"], marks, id)
        )
        conn.commit()
        conn.close()

        if cursor.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        logger.info("Student record updated")
        return jsonify({"message": "Student updated successfully"})

    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid marks"}), 400


# DELETE - Remove student
@student_routes.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    conn = get_connection()
    cursor = conn.execute(
        "DELETE FROM students WHERE id=?", (id,)
    )
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    logger.info("Student record deleted")
    return jsonify({"message": "Student deleted successfully"})
