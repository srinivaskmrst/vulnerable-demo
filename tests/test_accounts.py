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


def test_sql_injection_attempt_is_neutralized():
    db = _db()
    # Attempting SQL injection like ' OR '1'='1 should return no results (or literal match) instead of all accounts
    res = find_account(db, "acc-1' OR '1'='1")
    assert res == []
