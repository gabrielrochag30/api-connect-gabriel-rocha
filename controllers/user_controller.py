import json
import os

DATA_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "users.json"
)


def load_users():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_users(users):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4, ensure_ascii=False)


def generate_id(users):
    if not users:
        return 1

    return max(user["id"] for user in users) + 1


def get_all_users():
    return load_users()


def create_user(data):
    users = load_users()

    new_user = {
        "id": generate_id(users),
        "name": data["name"],
        "email": data["email"]
    }

    users.append(new_user)
    save_users(users)

    return new_user

def get_user_by_id(user_id):
    users = load_users()

    for user in users:
        if user["id"] == user_id:
            return user

    return None