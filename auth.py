import json
import os

USERS_FILE = "users.json"

# ==========================================
# CREATE USERS FILE
# ==========================================

if not os.path.exists(USERS_FILE):

    with open(USERS_FILE, "w") as file:
        json.dump({}, file)

# ==========================================
# LOAD USERS
# ==========================================

def load_users():

    with open(USERS_FILE, "r") as file:
        return json.load(file)

# ==========================================
# SAVE USERS
# ==========================================

def save_users(users):

    with open(USERS_FILE, "w") as file:
        json.dump(users, file)

# ==========================================
# REGISTER USER
# ==========================================

def register_user(username, password):

    users = load_users()

    if username in users:
        return False

    users[username] = password

    save_users(users)

    return True

# ==========================================
# LOGIN USER
# ==========================================

def login_user(username, password):

    users = load_users()

    if username in users and users[username] == password:
        return True

    return False