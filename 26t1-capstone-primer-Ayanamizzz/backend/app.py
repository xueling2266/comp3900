from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this
def _error(message):
    return jsonify({"error": message}), 404

def _parse_json_body():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None
    return data


@app.errorhandler(Exception)
def handle_unexpected_error(_err):
    return _error("Unexpected server error")

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    return jsonify(db.get_all_students()), 200


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    student_data = _parse_json_body()
    if student_data is None:
        return _error("Invalid request body")
    
    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark")

    if not isinstance(name, str) or not name.strip():
        return _error("Invalid name")
    if not isinstance(course, str) or not course.strip():
        return _error("Invalid course")
    if mark is None:
        mark = 0
    if not isinstance(mark, int) or mark < 0 or mark > 100:
        return _error("Invalid mark")
    
    created_student = db.insert_student(name.strip(), course.strip(), mark)
    return jsonify(created_student), 200


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    student = db.get_student_by_id(student_id)
    if student is None:
        return _error("Student not found")

    data = _parse_json_body()
    if data is None:
        return _error("Invalid request body")

    if "name" in data:
        new_name = data.get("name")
        if not isinstance(new_name, str) or not new_name.strip():
            return _error("Invalid name")
        data["name"] = new_name.strip()

    if "course" in data:
        new_course = data.get("course")
        if not isinstance(new_course, str) or not new_course.strip():
            return _error("Invalid course")
        data["course"] = new_course.strip()

    if "mark" in data:
        new_mark = data.get("mark")
        if not isinstance(new_mark, int) or new_mark < 0 or new_mark > 100:
            return _error("Invalid mark")
    
    updated_student = db.update_student(
        student_id,
        name=data.get("name"),
        course=data.get("course"),
        mark=data.get("mark"),
    )
    return jsonify(updated_student), 200
            
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    student = db.delete_student(student_id)
    if student is None:
        return _error("Student not found")
    return jsonify(student), 200


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    students = db.get_all_students()
    marks = []
    for student in students:
        mark = student.get("mark")
        if isinstance(mark, int):
            marks.append(mark)

    if not marks:
        return jsonify({
            "count": len(students),
            "average": None,
            "min": None,
            "max": None,
        }), 200

    return jsonify({
        "count": len(students),
        "average": sum(marks) / len(marks),
        "min": min(marks),
        "max": max(marks),
    }), 200

@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
