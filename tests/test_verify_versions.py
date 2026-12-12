# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Every restatement of the release version is checked, and each drift fails.

The tree is copied into a temporary directory and one source at a time is
moved off the version, so each check is seen to catch its own drift.
"""

from __future__ import annotations

import importlib.util
import re
import runpy
import shutil
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parent.parent
SOURCES = (
    "pyproject.toml",
    "CHANGELOG.md",
    "CITATION.cff",
    "README.md",
    "SECURITY.md",
    "pain001_loader_mt101/__init__.py",
    "requirements/runtime.in",
)


def _script() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "verify_versions", ROOT / "scripts" / "verify_versions.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    """A copy of every version-bearing file, plus the release notes."""
    for name in SOURCES:
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / name, target)
    shutil.copytree(ROOT / "releases", tmp_path / "releases")
    return tmp_path


def _version(root: Path) -> str:
    return str(_script().pyproject_version(root))


def _rewrite(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{old!r} not in {path.name}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def test_the_tree_agrees() -> None:
    assert _script().problems(ROOT) == []


def test_main_reports_ok(capsys: pytest.CaptureFixture[str]) -> None:
    assert _script().main() == 0
    assert "OK" in capsys.readouterr().out


def test_a_stale_dunder_version_fails(tree: Path) -> None:
    v = _version(tree)
    _rewrite(
        tree / "pain001_loader_mt101/__init__.py",
        f'__version__ = "{v}"',
        '__version__ = "0.0.1"',
    )
    assert _script().problems(tree) == [
        "pain001_loader_mt101/__init__.py: __version__ is 0.0.1"
    ]


def test_a_missing_changelog_heading_fails(tree: Path) -> None:
    v = _version(tree)
    _rewrite(tree / "CHANGELOG.md", f"## [{v}]", "## [9.9.9]")
    assert _script().problems(tree) == [f"CHANGELOG.md: no ## [{v}] heading"]


def test_a_stale_citation_fails(tree: Path) -> None:
    v = _version(tree)
    _rewrite(tree / "CITATION.cff", f'version: "{v}"', 'version: "0.0.1"')
    assert _script().problems(tree) == ["CITATION.cff: version is 0.0.1"]


def test_missing_release_notes_fail(tree: Path) -> None:
    v = _version(tree)
    (tree / "releases" / f"v{v}.md").unlink()
    assert _script().problems(tree) == [f"releases/v{v}.md: missing"]


def test_release_notes_for_another_version_fail(tree: Path) -> None:
    v = _version(tree)
    _rewrite(
        tree / "releases" / f"v{v}.md",
        f"pain001-loader-mt101 v{v}",
        "pain001-loader-mt101 v0.0.1",
    )
    assert _script().problems(tree) == [f"releases/v{v}.md: heading does not name v{v}"]


def test_a_stale_readme_callout_fails(tree: Path) -> None:
    v = _version(tree)
    _rewrite(
        tree / "README.md",
        f"Latest release: v{v}",
        "Latest release: v0.0.1",
    )
    assert _script().problems(tree) == ["README.md: latest release is v0.0.1"]


def test_a_missing_citation_is_reported(tree: Path) -> None:
    (tree / "CITATION.cff").unlink()
    assert _script().problems(tree) == ["CITATION.cff: missing"]


def test_a_stale_security_table_fails(tree: Path) -> None:
    v = _version(tree)
    _rewrite(tree / "SECURITY.md", f"`{v}` (latest)", "`0.0.1` (latest)")
    assert _script().problems(tree) == [
        "SECURITY.md: latest supported version is 0.0.1"
    ]


def _set_pyproject_dep(tree: Path, replacement: str) -> None:
    path = tree / "pyproject.toml"
    updated, count = re.subn(
        r'"pain001 >= [^"]+"', replacement, path.read_text(encoding="utf-8"), count=1
    )
    assert count == 1
    path.write_text(updated, encoding="utf-8")


def _set_runtime_in_dep(tree: Path, replacement: str) -> None:
    path = tree / "requirements/runtime.in"
    updated, count = re.subn(
        r"pain001>=[^\n]+", replacement, path.read_text(encoding="utf-8"), count=1
    )
    assert count == 1
    path.write_text(updated, encoding="utf-8")


def test_a_pain001_floor_below_the_release_fails(tree: Path) -> None:
    """The suite releases core first at one version: a floor below it lets
    an older core, with its older advisory floors, resolve."""
    v = _version(tree)
    _set_pyproject_dep(tree, '"pain001 >= 0.0.55, < 1"')
    assert _script().problems(tree) == [
        f"pyproject.toml: pain001>=0.0.55, the suite is at {v}"
    ]


def test_a_stale_runtime_in_floor_fails(tree: Path) -> None:
    v = _version(tree)
    _set_runtime_in_dep(tree, "pain001>=0.0.55,<1")
    assert _script().problems(tree) == [
        f"requirements/runtime.in: pain001>=0.0.55, the suite is at {v}"
    ]


def test_previous_patch_floor_passes_on_branch_and_fails_on_tag(
    tree: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Branch CI accepts ``patch - 1`` before Wave 1; tags enforce ``v``."""
    v = _version(tree)
    major, minor, patch = v.split(".")
    prev = f"{major}.{minor}.{int(patch) - 1}"
    _set_pyproject_dep(tree, f'"pain001 >= {prev}, < 1"')
    _set_runtime_in_dep(tree, f"pain001>={prev},<1")
    monkeypatch.setenv("GITHUB_REF", f"refs/heads/feat/v{v}")
    assert _script().problems(tree) == []
    monkeypatch.setenv("GITHUB_REF", f"refs/tags/v{v}")
    assert _script().problems(tree) == [
        f"pyproject.toml: pain001>={prev}, the suite is at {v}",
        f"requirements/runtime.in: pain001>={prev}, the suite is at {v}",
    ]
    _set_pyproject_dep(tree, f'"pain001 >= {v}, < 1"')
    _set_runtime_in_dep(tree, f"pain001>={v},<1")
    assert _script().problems(tree) == []


def test_a_missing_pain001_floor_fails(tree: Path) -> None:
    _set_pyproject_dep(tree, '"pain001"')
    assert _script().problems(tree) == ["pyproject.toml: no pain001>= floor"]


def test_a_pyproject_without_a_version_stops_the_check(tree: Path) -> None:
    _rewrite(tree / "pyproject.toml", f'version = "{_version(tree)}"', "")
    with pytest.raises(SystemExit, match="no version field"):
        _script().problems(tree)


def test_main_reports_each_problem_and_fails(
    tree: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    v = _version(tree)
    _rewrite(tree / "CITATION.cff", v, "0.0.1")
    script = _script()
    monkeypatch.setattr(script, "ROOT", tree)
    assert script.main() == 1
    assert "ERROR: CITATION.cff: version is 0.0.1" in capsys.readouterr().out


def test_the_script_runs_as_a_command(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as stopped:
        runpy.run_path(
            str(ROOT / "scripts" / "verify_versions.py"), run_name="__main__"
        )
    assert stopped.value.code == 0
    assert "OK: every version source agrees" in capsys.readouterr().out
