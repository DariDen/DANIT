import csv
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

csv_FILE = "students.csv"
field_NAMES = ["id", "first_name", "last_name", "age"]


def init_csv():
    if not os.path.exists(csv_FILE):
        with open(csv_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=field_NAMES)
            writer.writeheader()


def read_students():
    init_csv()
    students = []
    with open(csv_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["id"] = int(row["id"])
            row["age"] = int(row["age"])
            students.append(row)
    return students


def write_students(students):
    with open(csv_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=field_NAMES)
        writer.writeheader()
        writer.writerows(students)


def validate_payload(data, required_fields):
    if not data or not isinstance(data, dict):
        return "Тіло запиту порожнє або невірний JSON."

    allowed = set(required_fields)
    received = set(data.keys())

    extra_fields = received - allowed
    if extra_fields:
        return f"Передано неіснуючі або недозволені поля: {', '.join(extra_fields)}"

    missing_fields = allowed - received
    if missing_fields:
        return f"Відсутні обов'язкові поля: {', '.join(missing_fields)}"

    if "age" in data:
        if not isinstance(data["age"], int) or isinstance(data["age"], bool) or data["age"] <= 0:
            return "Поле 'age' має бути додатним цілим числом."

    for text_field in ("first_name", "last_name"):
        if text_field in data:
            if not isinstance(data[text_field], str) or not data[text_field].strip():
                return f"Поле '{text_field}' має бути непорожнім рядком."

    return None


@app.route("/students", methods=["GET"])
def get_students():
    students = read_students()
    last_name = request.args.get("last_name")

    if last_name is not None:
        matched = [student for student in students if student["last_name"].lower() == last_name.strip().lower()]
        if not matched:
            return jsonify({"error": f"Студентів із прізвищем '{last_name}' не знайдено."}), 404
        return jsonify(matched), 200

    return jsonify(students), 200


@app.route("/students/<int:student_id>", methods=["GET"])
def get_student_by_id(student_id):
    students = read_students()
    for student in students:
        if student["id"] == student_id:
            return jsonify(student), 200
    return jsonify({"error": f"Студента з ID {student_id} не знайдено."}), 404


@app.route("/students/last_name/<string:last_name>", methods=["GET"])
def get_students_by_last_name_path(last_name):
    students = read_students()
    matched = [student for student in students if student["last_name"].lower() == last_name.strip().lower()]
    if not matched:
        return jsonify({"error": f"Студентів із прізвищем '{last_name}' не знайдено."}), 404
    return jsonify(matched), 200


@app.route("/students", methods=["POST"])
def create_student():
    data = request.get_json(silent=True)
    error = validate_payload(data, ["first_name", "last_name", "age"])
    if error:
        return jsonify({"error": error}), 400

    students = read_students()
    next_id = max((student["id"] for student in students), default=0) + 1

    new_student = {
        "id": next_id,
        "first_name": data["first_name"].strip(),
        "last_name": data["last_name"].strip(),
        "age": data["age"],
    }
    students.append(new_student)
    write_students(students)

    return jsonify(new_student), 201


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student_put(student_id):
    data = request.get_json(silent=True)
    error = validate_payload(data, ["first_name", "last_name", "age"])
    if error:
        return jsonify({"error": error}), 400

    students = read_students()
    for student in students:
        if student["id"] == student_id:
            student["first_name"] = data["first_name"].strip()
            student["last_name"] = data["last_name"].strip()
            student["age"] = data["age"]
            write_students(students)
            return jsonify(student), 200

    return jsonify({"error": f"Студента з ID {student_id} не знайдено."}), 404


@app.route("/students/<int:student_id>", methods=["PATCH"])
def update_student_patch(student_id):
    data = request.get_json(silent=True)
    error = validate_payload(data, ["age"])
    if error:
        return jsonify({"error": error}), 400

    students = read_students()
    for student in students:
        if student["id"] == student_id:
            student["age"] = data["age"]
            write_students(students)
            return jsonify(student), 200

    return jsonify({"error": f"Студента з ID {student_id} не знайдено."}), 404


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    students = read_students()
    updated_students = [student for student in students if student["id"] != student_id]

    if len(updated_students) == len(students):
        return jsonify({"error": f"Студента з ID {student_id} не знайдено."}), 404

    write_students(updated_students)
    return jsonify({"message": f"Студента з ID {student_id} успішно видалено."}), 200


if __name__ == "__main__":
    init_csv()
    app.run(host="127.0.0.1", port=5050 , debug=True)
