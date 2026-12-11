# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""README.md keeps the shape every repository in the family shares.

The canonical layout is ``~/Code/README-TEMPLATE.md``: the same top-level
headings in the same order, a badge row of ``height="28"`` images, the
demo under it, and no ``{{PLACEHOLDER}}`` left unfilled.
"""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
PROJECT = "pain001-loader-mt101"
LOGO_URL = f"https://cloudcdn.pro/{PROJECT}/v1/logos/{PROJECT}.svg"
DEMO_URL = f"https://cloudcdn.pro/{PROJECT}/v1/images/demo-0.0.98.gif"
COPYRIGHT_LINE = (
    'Copyright &copy; 2026 <a href="https://sebastienrousseau.com/" '
    'rel="author">Sebastien Rousseau</a>.'
)

HEADINGS = [
    "Contents",
    "Install",
    "Requirements",
    "Quick Start",
    f"The {PROJECT} ecosystem",
    "Capabilities at a glance",
    "Ecosystem comparison",
    "Benchmarks",
    "Features",
    "Configuration",
    "Examples",
    f"When not to use {PROJECT}",
    "Development",
    "Security",
    "Documentation",
    "Stability guarantees",
    "License",
]


def _text() -> str:
    return README.read_text(encoding="utf-8")


def test_top_level_headings_follow_the_template() -> None:
    found = re.findall(r"^## (.+)$", _text(), re.MULTILINE)
    assert found == HEADINGS


def test_no_template_placeholder_is_left() -> None:
    assert re.findall(r"\{\{[A-Z0-9_]+[^}]*\}\}", _text()) == []


def test_every_badge_is_28_pixels_high() -> None:
    text = _text()
    assert f'src="{LOGO_URL}"' in text
    assert "\u2014" not in text
    assert text.rstrip().endswith(COPYRIGHT_LINE)
    row = text.split('<p align="center">')[3]
    badges = re.findall(r"<img [^>]*>", row)
    assert len(badges) == 6
    assert all('height="28"' in badge for badge in badges)


def test_the_demo_sits_under_the_badges_and_exists() -> None:
    demo = _text().split('<p align="center">')[4]
    assert f'src="{DEMO_URL}"' in demo
    assert (ROOT / ".github" / "demo.gif").is_file()
    assert (ROOT / ".github" / "demo.tape").is_file()


def test_every_image_is_an_absolute_url() -> None:
    """PyPI does not resolve relative paths, so every image is absolute."""
    sources = re.findall(r'(?:src|srcset)="([^"]+)"', _text())
    assert sources
    assert all(source.startswith("https://") for source in sources), sources
    assert all(urlparse(s).hostname != "raw.githubusercontent.com" for s in sources), (
        sources
    )


def test_the_quick_start_runs_and_validates() -> None:
    """The Quick Start is the first code a reader copies; it must work."""
    snippet = re.search(r"```python\n(.*?)```", _text(), re.DOTALL)
    assert snippet is not None
    exec(compile(snippet.group(1), "README.md", "exec"), {})


def _section(title: str) -> str:
    text = _text()
    start = text.index(f"\n## {title}\n")
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else len(text)]


def test_the_documentation_section_opens_with_the_four_family_links() -> None:
    """Every repository in the family links the same four documents first."""
    first = _section("Documentation").split("\n\n")[1]
    labels = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", first)
    assert labels == [
        ("User manual", "https://sebastienrousseau.com/pain001-loader-mt101/"),
        ("API reference", "docs/api.md"),
        ("Developer docs", "DEVELOPMENT.md"),
        ("Family map", f"#the-{PROJECT}-ecosystem"),
    ]


SUITE = (
    "pain001",
    "pain001-mcp",
    "pain001-lsp",
    "pain001-loader-mt101",
    "pain001-loader-xlsx",
    "pain001-mockbank",
    "pain001-plugin-template",
    "pain001-fast",
    "pain001.com",
    "pain001-sdk-go",
    "pain001-sdk-java",
    "pain001-sdk-rust",
    "pain001-sdk-dotnet",
    "pain001-sdk-cpp",
)


def test_the_ecosystem_table_names_every_suite_member() -> None:
    """The suite is fourteen repositories (core docs/ecosystem.json)."""
    rows = re.findall(
        r"^\| (?:\*\*)?\[?`?([\w.-]+)`?",
        _section(f"The {PROJECT} ecosystem"),
        re.MULTILINE,
    )
    assert tuple(r for r in rows if r not in {"Component", ":"}) == SUITE
