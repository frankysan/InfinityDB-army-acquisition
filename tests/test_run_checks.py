"""Checks for the standalone focused-test adapter."""

import pytest

from tools import run_checks


@pytest.mark.parametrize(
    "targets",
    [[], ["tests/test_api.py"], ["tests/test_history_archive.py", "tests/test_snapshot_manifest_publication.py"]],
)
def test_selected_modules(monkeypatch, targets):
    calls = []
    monkeypatch.setattr(run_checks.pytest, "main", lambda args: calls.append(args) or 1)
    assert run_checks.main(targets) == 1
    assert calls == [["-q", *targets]]


@pytest.mark.parametrize(
    "targets",
    [
        ["--collect-only"],
        ["tests/test_api.py::test_case"],
        ["../tests/test_api.py"],
        ["tests/test_missing_module_for_adapter.py"],
        ["tests/test_api.py", "tests/test_api.py"],
        [f"tests/test_module_{index}.py" for index in range(9)],
    ],
)
def test_invalid_selection_never_launches_pytest(monkeypatch, targets):
    monkeypatch.setattr(run_checks.pytest, "main", lambda args: pytest.fail("unexpected launch"))
    with pytest.raises(SystemExit) as exc:
        run_checks.main(targets)
    assert exc.value.code == 2
