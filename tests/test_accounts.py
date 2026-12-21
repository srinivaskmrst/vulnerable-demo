from app.accounts import add_account, connect, find_account


def _db():
    conn = connect()
    add_account(conn, "acc-1", "alice", 100.0)
    add_account(conn, "acc-2", "bob", 250.0)
    return conn


def test_find_existing_account():
    assert find_account(_db(), "acc-1") == [("acc-1", "alice", 100.0)]


def test_unknown_account_returns_nothing():
    assert find_account(_db(), "acc-404") == []


def test_sql_injection_attempt_returns_nothing():
    # Regression test for CWE-89: passing SQL payload should not bypass authentication or leak data.
    db = _db()
    malicious_input = "' OR '1'='1"
    res = find_account(db, malicious_input)
    assert res == []
