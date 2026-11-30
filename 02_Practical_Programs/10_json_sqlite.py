import json
import sqlite3

student = {"name": "Asha", "score": 91}
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

with sqlite3.connect("students.db") as db:
    db.execute("CREATE TABLE IF NOT EXISTS students (name TEXT, score INTEGER)")
    db.execute("INSERT INTO students VALUES (?, ?)",
               (student["name"], student["score"]))
    print(db.execute("SELECT * FROM students").fetchall())
