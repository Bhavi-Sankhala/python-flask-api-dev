from flask import Blueprint, request, jsonify
from .services import add_student, add_marks, get_marksheet

student_routes = Blueprint("student_routes", __name__)

@student_routes.route("/students", methods=["POST"])
def create_student():
    data = request.get_json()
    return jsonify(add_student(data["name"], data["roll_no"], data["class"]))

@student_routes.route("/marks", methods=["POST"])
def create_marks():
    data = request.get_json()
    return jsonify(add_marks(data["roll_no"], data["subject"], data["marks"]))

@student_routes.route("/marksheet/<roll_no>", methods=["GET"])
def view_marksheet(roll_no):
    return jsonify(get_marksheet(roll_no))
