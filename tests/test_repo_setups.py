"""Alle Setup-Dateien im Repository müssen fehlerfrei validieren."""
import pytest

from botc.validate import all_setup_files, validate_file

FILES = all_setup_files()


@pytest.mark.parametrize("path", FILES, ids=[f"{p.parent.name}/{p.name}" for p in FILES])
def test_setup_file_has_no_errors(path):
    problems = [f"{k}: {i}" for k, issues in validate_file(path).items() for i in issues if i.level == "error"]
    assert not problems, "\n".join(problems)


def test_fixture_file_validates():
    from pathlib import Path
    fx = Path(__file__).parent / "fixtures" / "trouble-brewing" / "09-spieler.yaml"
    problems = [str(i) for issues in validate_file(fx).values() for i in issues if i.level == "error"]
    assert not problems, problems
