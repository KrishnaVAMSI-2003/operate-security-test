import hashlib
import sqlite3


def find_user(name):
    db = sqlite3.connect("app.db")
    return db.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall()


def password_hash(password):
    return hashlib.md5(password.encode()).hexdigest()
