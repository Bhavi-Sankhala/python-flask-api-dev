from flask import Blueprint, request, jsonify
from .services import add_student, get_students

api = Blueprint("api", __name__)

@api.route("/students", methods=["POST"])
def create_student():
    data = request.json
    add_student(data["name"], data["roll"])
    return jsonify({"msg": "Student added"})

@api.route("/students", methods=["GET"])
def fetch_students():
    students = get_students()
    return jsonify(students)
