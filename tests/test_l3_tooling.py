# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""100% line and branch coverage tests for L3 stdlib verification scripts."""

from __future__ import annotations

import runpy
import subprocess
import sys
from pathlib import Path

import pytest

from scripts import (
    check_api,
    check_dependencies,
    check_links,
    check_reproducible,
)

ROOT = Path(__file__).resolve().parents[1]


def test_check_api_extract_and_compare_all_branches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Cover every AST extraction, signature comparison and CLI branch."""
    old_src = """
PUBLIC_CONST = 1
TYPED_CONST: int = 2
_PRIVATE_CONST = 3
_TYPED_PRIV: int = 4
a, b = (1, 2)
pass

class _Hidden:
    pass

class Loader:
    x = 1
    def __init__(self, a: int, b: int = 1, *, flag: bool = False) -> None:
        pass
    def load(self, *args: object, **kwargs: object) -> None:
        pass
    def _helper(self) -> None:
        pass

def top(x: int, y: int = 2, *, opt: str = "ok") -> int:
    return x

def _priv() -> None:
    pass
"""
    old_api = check_api.extract_api(old_src)
    assert "PUBLIC_CONST" in old_api
    assert "TYPED_CONST" in old_api
    assert "_PRIVATE_CONST" not in old_api
    assert "_TYPED_PRIV" not in old_api
    assert "Loader" in old_api
    assert "Loader.__init__" in old_api
    assert "Loader.load" in old_api
    assert "Loader._helper" not in old_api
    assert "_Hidden" not in old_api
    assert "_priv" not in old_api

    # Compare: removed symbol, kind change, positional increase, max_pos shrink,
    # added req kw, removed kw, and **kwargs allowance.
    new_src = """
PUBLIC_CONST = 1
def TYPED_CONST() -> None:
    pass

class Loader:
    def __init__(self, a: int, b: int, *, req: int) -> None:
        pass
    def load(self, only_one: int, **kwargs: object) -> None:
        pass

def top(x: int) -> int:
    return x
"""
    issues = check_api.compare_apis(old_api, check_api.extract_api(new_src))
    assert any("TYPED_CONST: symbol kind changed" in i for i in issues)
    assert any("required positional args rose" in i for i in issues)
    assert any("added required kw-only args" in i for i in issues)
    assert any("removed keyword parameters" in i for i in issues)
    assert any("accepted positional args shrank" in i for i in issues)

    assert "PUBLIC_CONST: public symbol removed" in check_api.compare_apis(old_api, {})

    # _public_modules filters non-package, non-py, and private files.
    mods = check_api._public_modules(
        [
            "other/mod.py",
            "pkg/notes.txt",
            "pkg/__init__.py",
            "pkg/_internal.py",
            "pkg/api.py",
        ],
        "pkg",
    )
    assert mods == ["pkg/__init__.py", "pkg/api.py"]

    # Real repo passes.
    assert check_api.main(["--root", str(ROOT)]) == 0

    # No baseline tag path.
    empty_repo = tmp_path / "empty"
    empty_repo.mkdir()
    assert check_api.main(["--root", str(empty_repo)]) == 0

    # Simulated git tag with removed module and breaking change.
    repo = tmp_path / "repo"
    (repo / "pkg").mkdir(parents=True)
    (repo / "pkg" / "__init__.py").write_text("def f(a, b): pass\n", encoding="utf-8")

    def fake_git(_root: Path, *args: str) -> str:
        if args[:2] == ("tag", "--list"):
            return "v0.0.1\nv0.0.2\n"
        if args[:2] == ("ls-tree", "--name-only") and args[2] == "v0.0.1":
            return ""
        if args[:2] == ("ls-tree", "--name-only") and args[2] == "v0.0.2":
            return "pkg\n"
        if args[:3] == ("ls-tree", "-r", "--name-only"):
            return "pkg/__init__.py\npkg/gone.py\n"
        if args[0] == "show":
            return "def f(a): pass\n"
        return ""

    monkeypatch.setattr(check_api, "_git", fake_git)
    assert check_api.baseline_tag(repo, "pkg") == "v0.0.2"
    assert check_api.main(["--root", str(repo), "--package", "pkg"]) == 1

    def fake_git_clean(_root: Path, *args: str) -> str:
        if args[:2] == ("tag", "--list"):
            return "v0.0.2\n"
        if args[:2] == ("ls-tree", "--name-only"):
            return "pkg\n"
        if args[:3] == ("ls-tree", "-r", "--name-only"):
            return "pkg/__init__.py\n"
        if args[0] == "show":
            return "def f(a, b): pass\n"
        return ""

    monkeypatch.setattr(check_api, "_git", fake_git_clean)
    assert check_api.main(["--root", str(repo), "--package", "pkg"]) == 0


def test_check_api_dunder_main(monkeypatch: pytest.MonkeyPatch) -> None:
    """Execute check_api as __main__."""
    monkeypatch.setattr(sys, "argv", ["check_api.py", "--root", str(ROOT)])
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(str(ROOT / "scripts" / "check_api.py"), run_name="__main__")
    assert exc.value.code == 0


def test_check_dependencies_all_branches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Cover measure, compare, update ratchet and CLI failure paths."""
    assert check_dependencies.main(["--root", str(ROOT)]) == 0

    # Empty dir (no pyproject, no requirements, missing baseline).
    empty = tmp_path / "empty"
    empty.mkdir()
    assert check_dependencies.measure(empty) == {}
    assert check_dependencies.main(["--root", str(empty)]) == 1

    # Create pyproject + requirements, write initial baseline.
    proj = tmp_path / "proj"
    (proj / "requirements").mkdir(parents=True)
    (proj / "pyproject.toml").write_text(
        '[project]\ndependencies = ["a>=1"]\n', encoding="utf-8"
    )
    (proj / "requirements" / "runtime.txt").write_text("a==1.0\n", encoding="utf-8")
    assert check_dependencies.main(["--root", str(proj), "--update"]) == 0
    assert check_dependencies.main(["--root", str(proj)]) == 0

    # Ratchet down with --update succeeds; without --update prompts for --update.
    (proj / "pyproject.toml").write_text(
        "[project]\ndependencies = []\n", encoding="utf-8"
    )
    assert check_dependencies.main(["--root", str(proj)]) == 1
    assert check_dependencies.main(["--root", str(proj), "--update"]) == 0

    # Increase fails both normal run and --update!
    (proj / "pyproject.toml").write_text(
        '[project]\ndependencies = ["a>=1", "b>=1"]\n', encoding="utf-8"
    )
    (proj / "requirements" / "extra.txt").write_text("b==1.0\n", encoding="utf-8")
    assert check_dependencies.main(["--root", str(proj)]) == 1
    assert check_dependencies.main(["--root", str(proj), "--update"]) == 1

    # Removed file from baseline is flagged.
    probs = check_dependencies.compare({}, {"old.txt": 1})
    assert probs == ["old.txt: removed; run with --update to shrink the baseline"]

    monkeypatch.setattr(sys, "argv", ["check_dependencies.py", "--root", str(ROOT)])
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(
            str(ROOT / "scripts" / "check_dependencies.py"), run_name="__main__"
        )
    assert exc.value.code == 0


def test_check_links_all_branches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Cover Markdown links, repo URLs, CDN image rule, HTML author check and CLI."""
    assert check_links.main(["--root", str(ROOT)]) == 0

    # Empty dir with no README and empty HTML dir.
    site = tmp_path / "empty_site"
    site.mkdir()
    assert check_links.check_markdown(site, "o/r") == []
    assert check_links.check_html_author(site) == [f"{site}: no HTML pages found"]

    # Directory with broken links, broken anchors, raw image, repo main URLs,
    # skipped directory, and HTML pages with and without author link.
    proj = tmp_path / "proj"
    (proj / ".venv").mkdir(parents=True)
    (proj / ".venv" / "ignored.md").write_text("[x](nope.md)\n", encoding="utf-8")
    (proj / "target.md").write_text("# Real Heading\n", encoding="utf-8")
    (proj / "README.md").write_text(
        "# Title\n\n"
        '<img src="https://raw.githubusercontent.com/o/r/main/demo.gif" />\n'
        '<img src="https://cloudcdn.pro/r/v1/images/demo-0.0.1.gif" />\n'
        "[ok](target.md#real-heading)\n"
        "[self](#title)\n"
        "[bad-anchor](target.md#missing-anchor)\n"
        "[bad-file](missing.md)\n"
        "[ext](https://example.com/a)\n"
        "[repo-ok](https://github.com/o/r/blob/main/target.md)\n"
        "[repo-other](https://github.com/o/r/releases)\n"
        "[repo-bad](https://github.com/o/r/blob/main/gone.md)\n"
        "[dir-link](.)\n",
        encoding="utf-8",
    )
    html = proj / "html"
    html.mkdir()
    (html / "good.html").write_text(
        f"<html><body>{check_links.AUTHOR_SNIPPET}</body></html>",
        encoding="utf-8",
    )
    (html / "bad.html").write_text(
        "<html><body>no footer</body></html>", encoding="utf-8"
    )
    (html / "fragment.html").write_text("fragment without html tag", encoding="utf-8")

    assert (
        check_links.main(
            ["--root", str(proj), "--repo-slug", "o/r", "--html", str(html)]
        )
        == 1
    )

    # Fix bad.html and README so --html passes cleanly too.
    (html / "bad.html").unlink()
    (proj / "README.md").write_text("# Title\n\n[ok](target.md)\n", encoding="utf-8")
    assert (
        check_links.main(
            ["--root", str(proj), "--repo-slug", "o/r", "--html", str(html)]
        )
        == 0
    )

    monkeypatch.setattr(sys, "argv", ["check_links.py", "--root", str(ROOT)])
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(str(ROOT / "scripts" / "check_links.py"), run_name="__main__")
    assert exc.value.code == 0


def test_check_reproducible_all_branches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Cover epoch resolution, real double build, mismatch detection and errors."""
    # Env epoch override vs git fallback vs non-git fallback.
    monkeypatch.setenv("SOURCE_DATE_EPOCH", "1700000123")
    assert check_reproducible._epoch(ROOT) == "1700000123"
    monkeypatch.delenv("SOURCE_DATE_EPOCH", raising=False)
    assert check_reproducible._epoch(ROOT).isdigit()
    assert check_reproducible._epoch(tmp_path) == "1700000000"

    # _digests ignores subdirectories.
    sub = tmp_path / "d"
    (sub / "nested").mkdir(parents=True)
    (sub / "a.whl").write_bytes(b"wheel")
    assert set(check_reproducible._digests(sub)) == {"a.whl"}

    # Exercise build_once success and failure branches deterministically
    # without requiring the optional `build` PyPI front-end in test-only envs.
    real_run = subprocess.run

    def stub_build_run(
        cmd: list[str], **kwargs: object
    ) -> subprocess.CompletedProcess[str]:
        if len(cmd) >= 5 and cmd[1:3] == ["-m", "build"]:
            out_idx = cmd.index("--outdir") + 1
            target_root = Path(cmd[-1])
            if not (target_root / "pyproject.toml").is_file():
                return subprocess.CompletedProcess(cmd, 1, "", "missing pyproject")
            (Path(cmd[out_idx]) / "pkg-0.0.1-py3-none-any.whl").write_bytes(b"whl")
            return subprocess.CompletedProcess(cmd, 0, "ok", "")
        return real_run(cmd, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(subprocess, "run", stub_build_run)
    assert check_reproducible.main(["--root", str(ROOT)]) == 0
    assert check_reproducible.main(["--root", str(tmp_path)]) == 1

    # Simulated non-deterministic build mismatch (different artifact sets & hashes).
    calls = 0

    def fake_build(_root: Path, _out: Path, _epoch: str) -> dict[str, str]:
        nonlocal calls
        calls += 1
        if calls == 1:
            return {"a.whl": "111", "only_a.tar.gz": "222"}
        return {"a.whl": "999"}

    monkeypatch.setattr(check_reproducible, "build_once", fake_build)
    assert check_reproducible.main(["--root", str(ROOT)]) == 1

    # Restore and run __main__ with fast stubbed build_once.
    monkeypatch.setattr(
        check_reproducible,
        "build_once",
        lambda _r, _o, _e: {"ok.whl": "abc"},
    )
    assert check_reproducible.main(["--root", str(ROOT)]) == 0

    # Exercise __main__ entry point against a fast synthetic package in tmp_path.
    pkg_dir = tmp_path / "fastpkg"
    (pkg_dir / "fastpkg").mkdir(parents=True)
    (pkg_dir / "fastpkg" / "__init__.py").write_text("", encoding="utf-8")
    (pkg_dir / "pyproject.toml").write_text(
        '[project]\nname = "fastpkg"\nversion = "0.0.1"\n'
        '[build-system]\nrequires = ["hatchling"]\n'
        'build-backend = "hatchling.build"\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(sys, "argv", ["check_reproducible.py", "--root", str(pkg_dir)])
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(
            str(ROOT / "scripts" / "check_reproducible.py"), run_name="__main__"
        )
    assert exc.value.code == 0


def test_gnumakefile_staged_install_and_uninstall(tmp_path: Path) -> None:
    """Verify GNUmakefile PREFIX/DESTDIR install and uninstall contract."""
    stage = tmp_path / "stage"
    res = subprocess.run(
        ["make", f"DESTDIR={stage}", "install"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, res.stderr
    lic = (
        stage
        / "usr"
        / "local"
        / "share"
        / "licenses"
        / "pain001-loader-mt101"
        / "LICENSE"
    )
    assert lic.is_file()
    unres = subprocess.run(
        ["make", f"DESTDIR={stage}", "uninstall"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert unres.returncode == 0, unres.stderr
    assert not lic.exists()
