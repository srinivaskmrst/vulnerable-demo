"""Monthly statement downloads for the demo payments service.

WARNING: this module is DELIBERATELY VULNERABLE. It exists only to test the
secfix remediation agents. Do not copy this code.
"""

from pathlib import Path

STATEMENTS_DIR = Path(__file__).resolve().parent / "statements"


def read_statement(filename: str, base_dir: Path = STATEMENTS_DIR) -> str:
    """Return the text of a customer's statement, e.g. read_statement("2026-11.txt")."""
    resolved_base = base_dir.resolve()
    path = (resolved_base / filename).resolve()
    try:
        path.relative_to(resolved_base)
    except ValueError:
        raise ValueError("Invalid filename or path traversal detected")
    return path.read_text(encoding="utf-8")
