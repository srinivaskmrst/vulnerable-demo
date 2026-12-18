# vulnerable-demo

**Deliberately vulnerable test repository** for the secfix remediation agents.
`app/accounts.py` contains a known SQL injection (CWE-89). Do not use this code anywhere.

Run the tests with `pip install -r requirements.txt` and then `pytest -q`.
