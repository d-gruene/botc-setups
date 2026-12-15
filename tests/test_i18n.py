"""Englische Übersetzungen: vollständig, aktuell, und der Abgleich erkennt Änderungen."""
import pytest

from botc import i18n
from botc.data import script_ids
from botc.validate import all_setup_files, load_file

FILES = all_setup_files()


def test_translation_files_are_not_setup_files():
    assert FILES and not any(i18n.is_translation_file(f) for f in FILES)


@pytest.mark.parametrize("path", FILES, ids=[f"{p.parent.name}/{p.name}" for p in FILES])
def test_setup_texts_translated(path):
    problems = i18n.check_setup_file(path, load_file(path)[1])
    assert not problems, "`python -m botc i18n sync` ausführen und übersetzen:\n" + "\n".join(problems)


@pytest.mark.parametrize("sid", script_ids())
def test_role_summaries_translated(sid):
    problems = i18n.check_roles(sid)
    assert not problems, "\n".join(problems)


def test_sync_marks_changed_source_as_stale():
    src = {"rationale": "neu", "tips": ["a", "b"]}
    old = {"rationale": {"src": i18n.fingerprint("alt"), "en": "old"},
           "tips": {"src": i18n.fingerprint(["a", "b"]), "en": ["A", "B"]}}
    entries, todo = i18n._sync_entries(src, old)
    assert entries["rationale"] == {"src": i18n.fingerprint("neu"), "en": "", "previous": "old"}
    assert entries["tips"] == old["tips"] and todo == 1
    assert i18n._problems(src, entries, "x") == ["x.rationale: 'previous' noch vorhanden – Übersetzung prüfen und Feld löschen"]
