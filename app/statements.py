"""Monthly statement downloads for the demo payments service.

WARNING: this module is DELIBERATELY VULNERABLE. It exists only to test the
secfix remediation agents. Do not copy this code.
"""

from pathlib import Path

STATEMENTS_DIR = Path(__file__).resolve().parent / "statements"


def read_statement(filename: str, base_dir: Path = STATEMENTS_DIR) -> str:
    """Return the text of a customer's statement, e.g. read_statement("2026-11.txt")."""
    # VULNERABLE (CWE-22): filename comes from the ?file= query parameter and is joined
    # to the statements folder without checking that the result stays inside it.
    path = base_dir / filename
    return path.read_text(encoding="utf-8")
