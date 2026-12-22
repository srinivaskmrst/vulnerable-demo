"""Monthly statement downloads for the demo payments service.

WARNING: this module is DELIBERATELY VULNERABLE. It exists only to test the
secfix remediation agents. Do not copy this code.
"""

from pathlib import Path

STATEMENTS_DIR = Path(__file__).resolve().parent / "statements"


def read_statement(filename: str, base_dir: Path = STATEMENTS_DIR) -> str:
    """Return the text of a customer's statement, e.g. read_statement("2026-11.txt")."""
    # Prevent path traversal (CWE-22) by resolving the path and checking that
    # it is strictly inside base_dir.
    base_resolved = base_dir.resolve()
    path = (base_dir / filename).resolve()
    if not path.is_relative_to(base_resolved):
        raise ValueError("Invalid file path")
    return path.read_text(encoding="utf-8")
