from pathlib import Path

from app.statements import read_statement


def test_reads_a_statement(tmp_path: Path) -> None:
    (tmp_path / "2026-11.txt").write_text("Closing balance: 250.00", encoding="utf-8")
    assert read_statement("2026-11.txt", base_dir=tmp_path) == "Closing balance: 250.00"


def test_reads_the_bundled_statement() -> None:
    assert "November 2026" in read_statement("2026-11.txt")


def test_path_traversal_prevention(tmp_path: Path) -> None:
    secret_file = tmp_path / "secret.txt"
    secret_file.write_text("TOP SECRET", encoding="utf-8")
    
    statements_dir = tmp_path / "statements"
    statements_dir.mkdir()
    
    import pytest
    with pytest.raises(ValueError):
        read_statement("../secret.txt", base_dir=statements_dir)

