import sqlite3


def add_member(name, tags=None):
    if tags is None:
        tags = []
    tags.append('new')
    return {'name': name, 'tags': tags}


def find_member(db_path, name):
    conn = sqlite3.connect(db_path)
    rows = conn.execute("SELECT * FROM members WHERE name = ?", (name,)).fetchall()
    return rows


def average_score(scores):
    try:
        total = sum(scores)
        return total / len(scores)
    except ZeroDivisionError:
        return 0