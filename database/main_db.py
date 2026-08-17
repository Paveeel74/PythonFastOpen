import sqlite3
import os

appdata = os.getenv("APPDATA")
app_folder = os.path.join(appdata, "PythonFastOpen") # Создание папки PythonFastOpen в APPDATA

os.makedirs(app_folder, exist_ok=True)

db_path = os.path.join(app_folder, "database.db")

conn = sqlite3.connect(db_path)
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS apps (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    path TEXT NOT NULL   
    )
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS combinations(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    apps TEXT NOT NULL   
    )
""")

conn.commit()


