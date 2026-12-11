import json
import requests

base_url = "http://127.0.0.1:5050/students"
result_FILE = "results.txt"


def log_step(step_title, response, log_lines):
    body = json.dumps(response.json(), ensure_ascii=False, indent=2)

    block = (
        f"{'=' * 60}\n"
        f"{step_title}\n"
        f"Метод та URL: {response.request.method} {response.request.url}\n"
        f"Статус-код: {response.status_code}\n"
        f"Відповідь:\n{body}\n"
    )
    print(block)
    log_lines.append(block)


def run_tests():
    log_lines = []

    # 1. Отримати всіх наявних студентів (GET)
    resp = requests.get(base_url)
    log_step("Отримати всіх наявних студентів (GET)", resp, log_lines)

    # 2. Створити трьох студентів (POST)
    new_students = [
        {"first_name": "Олена", "last_name": "Коваленко", "age": 20},
        {"first_name": "Максим", "last_name": "Бондаренко", "age": 21},
        {"first_name": "Ірина", "last_name": "Шевченко", "age": 19},
    ]
    created_id = []
    for id,student_data in enumerate(new_students, start=1):
        resp = requests.post(base_url, json=student_data)
        log_step(f"Створити студента #{id} (POST)", resp, log_lines)
        if resp.status_code == 201:
            created_id.append(resp.json()["id"])

    first_id, second_id, third_id = created_id[0], created_id[1], created_id[2]

    # 3. Отримати інформацію про всіх наявних студентів (GET)
    resp = requests.get(base_url)
    log_step("Отримати інформацію про всіх наявних студентів (GET)", resp, log_lines)

    # 4. Оновити вік другого студента (PATCH)
    resp = requests.patch(f"{base_url}/{second_id}", json={"age": 25})
    log_step(f"Оновити вік другого студента ID={second_id} (PATCH)", resp, log_lines)

    # 5. Отримати інформацію про другого студента (GET)
    resp = requests.get(f"{base_url}/{second_id}")
    log_step(f"Отримати інформацію про другого студента ID={second_id} (GET)", resp, log_lines)

    # 6. Оновити імʼя, прізвище та вік третього студента (PUT)
    updated_third = {"first_name": "Ірина", "last_name": "Мельник", "age": 22}
    resp = requests.put(f"{base_url}/{third_id}", json=updated_third)
    log_step(f"Оновити всі дані третього студента ID={third_id} (PUT)", resp, log_lines)

    # 7. Отримати інформацію про третього студента (GET)
    resp = requests.get(f"{base_url}/{third_id}")
    log_step(f"Отримати інформацію про третього студента ID={third_id} (GET)", resp, log_lines)

    # 8. Отримати всіх наявних студентів (GET)
    resp = requests.get(base_url)
    log_step("Отримати всіх наявних студентів (GET)", resp, log_lines)

    # 9. Видалити першого користувача (DELETE)
    resp = requests.delete(f"{base_url}/{first_id}")
    log_step(f"Видалити першого студента ID={first_id} (DELETE)", resp, log_lines)

    # 10. Отримати всіх наявних студентів (GET)
    resp = requests.get(base_url)
    log_step("Отримати всіх наявних студентів (GET)", resp, log_lines)

    # Запис результатів у файл results.txt
    with open(result_FILE, mode="w", encoding="utf-8") as file:
        file.writelines(log_lines)

    print(f"Результати успішно збережено у файл '{result_FILE}'.")


if __name__ == "__main__":
    run_tests()
