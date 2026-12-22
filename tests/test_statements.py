from pathlib import Path

from app.statements import read_statement


def test_reads_a_statement(tmp_path: Path) -> None:
    (tmp_path / "2026-11.txt").write_text("Closing balance: 250.00", encoding="utf-8")
    assert read_statement("2026-11.txt", base_dir=tmp_path) == "Closing balance: 250.00"


def test_reads_the_bundled_statement() -> None:
    assert "November 2026" in read_statement("2026-11.txt")
