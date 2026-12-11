# SPDX-License-Identifier: Apache-2.0 OR MIT

"""Sphinx configuration for pain001-loader-mt101 documentation."""

from __future__ import annotations

import importlib.metadata

project = "pain001-loader-mt101"
author = "Sebastien Rousseau"
copyright = "2023-2026, Sebastien Rousseau"
try:
    release = importlib.metadata.version("pain001-loader-mt101")
except importlib.metadata.PackageNotFoundError:
    release = "0.0.0+dev"
version = ".".join(release.split(".")[:2])

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "myst_parser",
]
myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
# The README is included as a page: its repository-relative links,
# diagram fences and heading levels are right for GitHub, not for Sphinx.
suppress_warnings = [
    "myst.xref_missing",
    "myst.header",
    "misc.highlighting_failure",
]
intersphinx_mapping = {"python": ("https://docs.python.org/3", None)}
html_theme = "furo"
html_title = f"pain001-loader-mt101 {release}"
# The footer's copyright line, with the author link, comes from
# _templates/page.html; Furo's own line would repeat it unlinked.
html_show_copyright = False
html_context = {"author_year": "2026"}
autodoc_member_order = "bysource"
autodoc_typehints = "description"

linkcheck_ignore = [
    r"https://github\.com/sebastienrousseau/pain001-loader-mt101/(blob|tree)/main/",
    r"https://github\.com/sebastienrousseau/pain001/blob/main/docs/IMPLEMENTATION-PLAN\.md",
    r"https://cloudcdn\.pro/.*",
]
