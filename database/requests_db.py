import sqlite3
from .main_db import cur, conn

def add_app_to_db(name: str, path: str):
    try:
        cur.execute(
            "INSERT INTO apps(name, path) VALUES (?, ?)",
            (name, path,)
        )

        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False



def get_app_path(name: str):
    cur.execute(
        "SELECT path FROM apps WHERE name = ?",
        (name,)
    )

    result = cur.fetchone()

    if result:
        return result[0]

    else:
        return None


def get_app_names_from_db():
    cur.execute(
        "SELECT name FROM apps"
    )

    result = cur.fetchall()

    if result:
        return [row[0] for row in result]

    else:       
        return None


def delete_app_from_db(name: str):
    cur.execute(
        "DELETE FROM apps WHERE name = ?",
        (name,)
    )

    if cur.rowcount == 0:
        return False

    conn.commit()
    return True


def add_combination_to_db(name: str, apps: str):
    cur.execute(
        "INSERT INTO combinations(name, apps) VALUES (?, ?)",
        (name, apps,)
    )

    conn.commit()


def get_combination_from_db(name: str):
    cur.execute(
        "SELECT apps FROM combinations WHERE name = ?",
        (name,)
    )

    result = cur.fetchone()

    if result:
        return result[0]
    
    else:
        return None


def get_all_combination_from_db():
    cur.execute(
        "SELECT name, apps FROM combinations"
    )

    result = cur.fetchall()

    if result:
        return result

    else:
        return None


def delete_combination_from_db(name: str):
    cur.execute(
        "DELETE FROM combinations WHERE name = ?",
        (name,)
    )

    if cur.rowcount == 0:
        return False

    conn.commit()
    return True