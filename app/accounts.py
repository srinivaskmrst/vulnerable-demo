"""Account lookups for the demo payments service.

WARNING: this repository is DELIBERATELY VULNERABLE. It exists only to test the
secfix remediation agents. Do not copy this code.
"""

import sqlite3


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS accounts (id TEXT PRIMARY KEY, owner TEXT, balance REAL)")
    return conn


def add_account(conn: sqlite3.Connection, account_id: str, owner: str, balance: float) -> None:
    conn.execute("INSERT INTO accounts (id, owner, balance) VALUES (?, ?, ?)", (account_id, owner, balance))
    conn.commit()


def find_account(conn: sqlite3.Connection, account_id: str):
    # SECFIX (CWE-89): use bound parameter instead of string concatenation.
    query = "SELECT id, owner, balance FROM accounts WHERE id = ?"
    return conn.execute(query, (account_id,)).fetchall()
