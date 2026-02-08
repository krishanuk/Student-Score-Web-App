import bcrypt
from db import fetch_one, execute

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")

def verify_password(password: str, password_hash: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))

def register_user(full_name: str, email: str, password: str):
    existing = fetch_one("SELECT id FROM users WHERE email=%s", (email,))
    if existing:
        return False, "Email already registered."
    pw_hash = hash_password(password)
    execute(
        "INSERT INTO users(full_name,email,password_hash) VALUES(%s,%s,%s)",
        (full_name, email, pw_hash),
    )
    return True, "Account created. Please login."

def login_user(email: str, password: str):
    user = fetch_one("SELECT id, full_name, email, password_hash FROM users WHERE email=%s", (email,))
    if not user:
        return False, None, "Invalid email or password."
    if not verify_password(password, user["password_hash"]):
        return False, None, "Invalid email or password."
    return True, {"id": user["id"], "full_name": user["full_name"], "email": user["email"]}, "Login successful."
