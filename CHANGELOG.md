<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
This package's version follows the [`pain001`](https://github.com/sebastienrousseau/pain001)
suite; the `0.0.1` release targets the `0.0.53` line of `pain001`.

## [0.0.98] - 2026-12-11

### Changed

- Release 0.0.98 in lockstep with the pain001 suite; `parse_mt101` and its
  emitted records behave identically to 0.0.97, keeping
  `pain001 >= 0.0.97, < 1` on pre-tag branches until core 0.0.98 publishes on
  PyPI while enforcing `0.0.98` on `refs/tags/v*` tag builds
  (`scripts/verify_versions.py`, `.github/workflows/release.yml`).
- Aligned `README.md` with the canonical portfolio standard: dedicated
  `pain001-loader-mt101` logo on `cloudcdn.pro`, `docs-manual` badge,
  `demo-0.0.98.gif` preview, 14-component ecosystem table, and linked author
  copyright footer.
- Hardened `.clusterfuzzlite/build.sh` to load the source tree via
  `PYTHONPATH` atop hash-pinned `requirements/runtime.txt`, clearing OpenSSF
  Scorecard `Pinned-Dependencies` alert #28.

## [0.0.97] - 2026-12-11

### Added

- Tier L3 portfolio compliance alignment (`.compliance.yml`, `GNUmakefile`
  `PREFIX`/`DESTDIR` staged install contract, `pkg/` verification and
  packaging docs, `docs/MIGRATION.md`, `docs/packaging.md`,
  `dependency-baseline.json`, and digest-pinned `.devcontainer/Dockerfile`).
- In-house standard-library CI gates: AST public-API breakage checker
  (`scripts/check_api.py`, `make api`), non-increasing third-party dependency
  ratchet (`scripts/check_dependencies.py`, `make dependencies`), offline
  Markdown/HTML link and author-link validator (`scripts/check_links.py`,
  `make linkcheck`), and reproducible double-build SHA-256 check
  (`scripts/check_reproducible.py`, `make reproducible`).
- ClusterFuzzLite continuous PR fuzzing (`.clusterfuzzlite/`,
  `.github/workflows/cflite-pr.yml`).

### Changed

- Moved the README demo URL to `cloudcdn.pro`, added the minimum-toolchain
  policy matrix and family implementation-plan link, expanded the CI test
  matrix across `ubuntu-latest` and `macos-latest`, and aligned
  `.github/pull_request_template.md` with the canonical portfolio template.

## [0.0.96] - 2026-12-07

### Changed

- Release 0.0.96 in lockstep with the pain001 suite. The parser and
  the records it emits are unchanged since 0.0.95.
- Requires pain001 0.0.96, the suite version this release ships in
  lockstep with. Suite Consistency pins the core's ecosystem check at
  `54a865e`, the pain001 0.0.96 release.
- Dependency updates from Dependabot #86 to #90: hypothesis
  6.170.33, soupsieve 4.1.4, mutmut 3.10.0 and filelock 4.3.3 in the
  hash-pinned development sets, and two GitHub Actions in the
  docs-lint and release workflows.
- The shared suite conformance file is split by theme into
  `tests/test_suite_conformance.py` (versioning, the coverage gate, the
  Python floor) and `tests/test_suite_conformance_tooling.py` (shipped
  files, toolchain, CI), each within the 500-line file ceiling and each
  with its own canonical stamp. Every assertion is unchanged;
  `_dev_spec` is split into helpers to bring it under the complexity
  ceilings, and a new check fails if either file goes missing.
- `tests/test_suite_conformance.py` and
  `tests/test_suite_conformance_tooling.py` take the current canonical
  copies from code-portfolio-compliance (`suite_conformance/`, rolled
  out with `tools/suite_rollout.py`): their docstrings and the
  self-check's failure message now say where to change them. No
  assertion changes. `CONTRIBUTING.md`, `AGENTS.md` and `DEVELOPMENT.md`
  now say the same, and no longer describe one file from one canonical
  set.

## [0.0.95] - 2026-12-06

### Changed

- Release 0.0.95 in lockstep with the pain001 suite. The parser and
  the records it emits are unchanged since 0.0.94.
- Requires pain001 0.0.95, the suite version this release ships in
  lockstep with. Suite Consistency pins the core's ecosystem check at
  `0926936`, the pain001 0.0.95 release.
- The hash-pinned sets move pain001 to 0.0.95; nothing else moves.

## [0.0.94] - 2026-12-05

### Changed

- Release 0.0.94 in lockstep with the pain001 suite.
- Requires pain001 0.0.94, the suite version this release ships in
  lockstep with. Suite Consistency pins the core's ecosystem check at
  `ab0d84c`, the pain001 0.0.94 release.
- The hash-pinned sets move pain001 to 0.0.94; nothing else moves.

### Fixed

- `requirements/lint.txt` pinned rpds-py 0.30.0 while
  `requirements/test.txt` pinned 2026.9.1, so `make install` silently
  downgraded rpds-py under the test tree and one resolve of both sets
  failed. The lint lock now pins 2026.9.1 too, and the two sets
  install together.

## [0.0.93] - 2026-12-04

### Changed

- Release 0.0.93 in lockstep with the pain001 suite.
- Requires pain001 0.0.93, the suite version this release ships in
  lockstep with. Suite Consistency pins the core's ecosystem check at
  `8d2058a`, the pain001 0.0.93 release.
- The hash-pinned sets move pain001 to 0.0.93; nothing else moves.
- SPDX headers, `CITATION.cff` and the package authors name the
  maintainer's GitHub noreply address in place of the personal one,
  as the core does. `KEYS.asc` is unchanged, so existing signed tags
  still verify. `tests/test_suite_conformance.py` is the core's new
  canonical copy, whose SPDX line changed the same way.

## [0.0.92] - 2026-12-03

### Changed

- `KEYS.asc` trusts a third maintainer signing key,
  `SHA256:YW6A305mrqvkDIkp1SY4E3K3kUlgnQx3vm3pSoYfu/0`
  (ECDSA P-256, held in Secretive on rousseau-mb-neo), which signs
  this release's commits and tag, so `git verify-tag` against
  `KEYS.asc` succeeds for them.
- Release 0.0.92 in lockstep with the pain001 suite.
- Requires pain001 0.0.92, the suite version this release ships in
  lockstep with. Suite Consistency pins the core's ecosystem check at
  `d1fa880`, the pain001 0.0.92 release.
- The hash-pinned sets move pain001 to 0.0.92 and pyyaml from 6.0.3
  to 6.0.4, the floor pain001 0.0.92 now declares; nothing else moves.
- certifi 2026.11.20 in the audit, build and docs sets, in place of
  Dependabot #77. The requirement inputs raise their floor to it, and
  the hashed sets were regenerated with `uv pip compile` so their
  platform markers stay universal.
- CI actions: github/codeql-action 4.39.5, sigstore/cosign-installer
  4.1.4 and anchore/sbom-action 0.24.4, in place of Dependabot #78.
  Every action stays pinned by commit SHA.

## [0.0.91] - 2026-11-25

### Changed

- Release 0.0.91 in lockstep with the pain001 suite.
- Requires pain001 0.0.91, the suite version this release ships in
  lockstep with. Suite Consistency pins the core's ecosystem check at
  `83de54e`, the pain001 0.0.91 release.
- The hash-pinned development sets take this week's Dependabot
  updates: ruff 0.17.6, hypothesis 6.170.17, filelock 4.3.1 (audit)
  and soupsieve 4.1.3 (docs). The requirement inputs raise their
  floors to the versions Dependabot proposed.
- CI actions: github/codeql-action 4.39.4 and ossf/scorecard-action
  2.6.0.

## [0.0.90] - 2026-11-16

### Changed

- Release 0.0.90 in lockstep with the pain001 suite.
- Requires pain001 0.0.90, the suite version this release ships in
  lockstep with.

## [0.0.89] - 2026-11-16

### Changed

- Release 0.0.89 in lockstep with the pain001 suite.
- Requires pain001 0.0.89, the suite version this release ships in
  lockstep with.
- The hash-pinned development sets take this week's Dependabot
  updates: myst-parser 5.2.0 with mdit-py-plugins 0.7.0, filelock
  4.2.10, complexipy 9.0.0, ruff 0.17.5, codespell 2.4.3 and
  hypothesis 6.170.15.
- The complexity ratchet's `compare()` is split into `_regressions()`
  and `_stale()`: complexipy 9 scores it at cognitive 18, over the
  ceiling of 15. The report it produces is unchanged.

### Fixed

- `make pip-compile` resolves `requirements/docs.in` at Python 3.11.5,
  the oldest version soupsieve 4 supports, and stops on the first
  failure. At 3.11 the docs set could not resolve and the loop
  swallowed the error, leaving `docs.txt` stale. `PIP_COMPILE_FLAGS`
  passes extra uv flags, such as `-P myst-parser`.

## [0.0.88] - 2026-11-14

### Changed

- Release 0.0.88 in lockstep with the pain001 suite.
- Requires pain001 0.0.88, the suite version this release ships in
  lockstep with.
- Suite Consistency pins the core's ecosystem check at `404ebb9`, the
  pain001 0.0.88 release, which audits the five SDK repositories with
  the rest of the family; the job is now named "Every family
  publication agrees". Regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`.
- The README's ecosystem table and AGENTS.md name the fourteen suite
  repositories: the Go, Java, Rust, .NET and C++ SDKs joined the family
  at 0.0.88.

### Security

- The docs toolchain requires soupsieve 4.0 or newer: earlier versions
  have a polynomial-time denial of service in the descendant combinator
  (GHSA-mmhr-3c5m-f64f). Only the hash-pinned docs set contained it, so
  the published package is unaffected. The docs set now compiles from
  Python 3.11.5, the oldest version soupsieve 4 supports.

## [0.0.87] - 2026-11-12

### Changed

- Release 0.0.87 in lockstep with the pain001 suite.
- Requires pain001 0.0.87, the suite version this release ships in
  lockstep with.
- Suite Consistency no longer runs on another workflow's completion
  (`workflow_run`). It audits the family daily and on dispatch, as the
  core's does, since that trigger runs with the default branch's trust
  whatever started it. Regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`.

### Added

- The README's Security section names the project's
  [OpenSSF Best Practices passing badge](https://www.bestpractices.dev/projects/15788),
  meeting the OpenSSF Best Practices silver criterion
  `documentation_achievements`.

### Fixed

- Suite Consistency pins the core's ecosystem check at `febcd0a`, which
  accepts the five pain001 SDK repositories as known members not yet
  released. From the 0.0.86 release until this change every scheduled
  run failed on them as undeclared repositories.
- `ROADMAP.md` listed mutation testing as a candidate although
  `mutation.yml` already runs it; it is now under Shipped.

## [0.0.86] - 2026-11-11

### Added

- Add a code of conduct (adapted from Contributor Covenant 2.1, the
  suite's shared text), issue forms, a pull request template, AGENTS.md
  and a markdownlint CI job (`docs-lint.yml`, configured in
  `.markdownlint-cli2.jsonc`); fix the Markdown it flagged.
- Run every example from the test suite (`tests/test_examples.py`), so
  each leg of the Python matrix proves they still work.
- Hold `scripts/` to the same 100% line and branch coverage floor as the
  package, with tests for the mutation gate, the complexity gate's
  duplicate-name path and each script's command-line entry point.
- Add DEVELOPMENT.md (toolchain, every CI gate and its local command,
  test layout, the coverage rationale, the release model), included in
  the manual with ARCHITECTURE.md; `.editorconfig`; a
  `.pre-commit-config.yaml` with every hook pinned by commit SHA; a
  devcontainer that runs `make install && make check`; and codespell in
  the docs-lint job, hash-pinned in `requirements/docs-lint.txt`, with
  `make docs-lint` to run it and markdownlint locally.
- Check every relative link and `#anchor` in the repository's Markdown
  on every test run (`tests/test_docs_links.py`), so a moved file or a
  renamed heading fails the pull request instead of the rendered manual.

### Changed

- Release 0.0.86 in lockstep with the pain001 suite and require core
  pain001 0.0.86; the locks resolve its published artifacts.
- SECURITY.md states the suite's response goals as the core does (no
  SLA; acknowledgement goal within 5 working days) instead of a 48-hour
  acknowledgement and 7-day triage the core does not commit to.
- CONTRIBUTING.md drops instructions that no longer matched the tree (a
  `test_stress.py` that does not exist, a 32-repository suite, a
  two-file version bump) and points to DEVELOPMENT.md.
- The README's ecosystem table lists all nine suite repositories, with
  the purposes the core's `docs/ecosystem.json` records; its
  Documentation section opens with the family's four links (manual, API
  reference, DEVELOPMENT.md, family map). `tests/test_readme_template.py`
  checks both.

### Removed

- `scripts/check_suite_consistency.py` and its test. No workflow ran it
  since the daily Suite Consistency job moved to the core's shared
  checker in 0.0.84, and its member list named five of the nine suite
  repositories.

## [0.0.85] - 2026-11-10

### Changed

- Release 0.0.85 in lockstep with the pain001 suite and require core
  pain001 0.0.85; the locks resolve its published artifacts.
- Point how-to questions in SUPPORT.md and maintainer offers in GOVERNANCE.md at this repository's GitHub issues; the suite does not use GitHub Discussions.

## [0.0.84] - 2026-11-09

### Added

- Audit all nine suite repositories and their publication channels daily and after publishing workflows, using the shared checker pinned to a core commit.

### Changed

- Release 0.0.84 with the suite and require core pain001 0.0.84. Regenerate dependency locks from the published core artifacts.

- Refresh the pinned CodeQL, cosign installer and GitHub release actions from Dependabot PR #53.

## [0.0.83] - 2026-11-09

Released in lockstep with [pain001 0.0.83](https://github.com/sebastienrousseau/pain001/releases/tag/v0.0.83). Nothing in this loader changed
beyond the version and the `pain001` floor. The pain.001.001.09 the
core writes from these records is the same as with 0.0.82; the core's
changes in 0.0.83 are to XML signing and signature verification, which
this loader does not use.

### Changed

- Requires `pain001 >= 0.0.83, < 1` (`pyproject.toml` and the
  `runtime`, `test`, `docs` and `lint` requirement sets; every
  requirement file that pins `pain001` regenerated with the command in
  its header).

## [0.0.82] - 2026-11-09

Released in lockstep with [pain001 0.0.82](https://github.com/sebastienrousseau/pain001/releases/tag/v0.0.82). Nothing in this loader changed
beyond the version and the `pain001` floor. The pain.001.001.09 the
core writes from these records is the same as with 0.0.81. If you add
the columns pain.001.001.04 to .08 need and render one of those, the
core now writes the default `service_level_code="SEPA"` there too.

### Changed

- Requires `pain001 >= 0.0.82, < 1` (`pyproject.toml` and the
  `runtime`, `test`, `docs` and `lint` requirement sets; every
  requirement file that pins `pain001` regenerated with the command in
  its header).
- Development tools: ruff 0.17.4, filelock 4.2.9 and hypothesis
  6.170.14 (Dependabot #49, #50 and #51).

## [0.0.81] - 2026-11-08

Released in lockstep with [pain001 0.0.81](https://github.com/sebastienrousseau/pain001/releases/tag/v0.0.81). Nothing in this loader changed
beyond the version and the `pain001` floor. In 0.0.81 the core checks
every IBAN and BIC and refuses rows that mix payment batches when it
loads them, so rows this loader returns are checked the same way as a
CSV file's.

### Changed

- Requires `pain001 >= 0.0.81, < 1` (`pyproject.toml` and the
  `runtime`, `test`, `docs` and `lint` requirement sets; every
  requirement file that pins `pain001` regenerated with the command in
  its header).

## [0.0.80] - 2026-11-07

Released in lockstep with `pain001` 0.0.80, a security release of the
core's REST API
([GHSA-vv3x-jpvc-w468](https://github.com/sebastienrousseau/pain001/security/advisories/GHSA-vv3x-jpvc-w468)).
Nothing in this loader changed beyond the version and the `pain001`
floor.

### Changed

- Requires `pain001 >= 0.0.80, < 1` (`pyproject.toml` and the
  `runtime`, `test`, `docs` and `lint` requirement sets; every
  requirement file that pins `pain001` regenerated with the command in
  its header).

## [0.0.79] - 2026-11-07

Released in lockstep with `pain001` 0.0.79. The parser is unchanged:
this release moves the `pain001` floor to 0.0.79, as the suite's
lockstep policy requires, and changes how the release page is written.

### Changed

- Requires `pain001 >= 0.0.79, < 1` (`pyproject.toml` and the
  `runtime`, `test`, `docs` and `lint` requirement sets; every
  requirement file that pins `pain001` regenerated with the command in
  its header).
- The release page is written by the release workflow in the suite's
  shape. A last `release-notes` job runs `scripts/release_notes.py
  publish` once every asset is attached: the title is `pain001-loader-mt101 X.Y.Z`,
  the Highlights come from `releases/vX.Y.Z.md`, What's Changed lists
  the pull requests merged since the previous release, and Checksums
  gives the SHA-256 of every asset. The 0.0.77 and 0.0.78 pages had to
  be rewritten by hand.
- `tests/test_release_notes.py` fails a pull request whose CHANGELOG
  dates the version while `releases/vX.Y.Z.md` is missing or has other
  than 2 to 4 highlights. Both files are vendored byte-identical from
  `pain001`.
- Mutation testing copies `releases/` and `CHANGELOG.md` into its
  sandbox, so the release-note check finds its inputs there if the
  mutation test selection ever includes it.

## [0.0.78] - 2026-11-07

Released in lockstep with `pain001` 0.0.78, which adds faces
(projections of a pain.001 document into UK Open Banking, Berlin Group
and ISO 20022 element names). The parser is unchanged: this release
moves the `pain001` floor to 0.0.78, as the suite's lockstep policy
requires.

### Changed

- Requires `pain001 >= 0.0.78, < 1` (`pyproject.toml` and the
  `runtime`, `test`, `docs` and `lint` requirement sets).

## [0.0.77] - 2026-11-06

Released in lockstep with `pain001` 0.0.77. The parser is unchanged:
this release moves the `pain001` floor to 0.0.77, as the suite's
lockstep policy requires, and carries the dependency updates merged
since 0.0.75. 0.0.76 was prepared on 2026-11-05 but never tagged or
published, so its changes ship here.

### Changed

- Requires `pain001 >= 0.0.77, < 1` (`pyproject.toml` and the
  `runtime`, `test`, `docs` and `lint` requirement sets).
- Development and CI tools: hatchling 1.33.0, pytest 9.2.0,
  pytest-benchmark 5.3.1, hypothesis 6.170.13, mypy 2.4.1, ruff 0.17.3,
  complexipy 8.3.0, mutmut 3.8.1 and certifi 2026.10.23; every
  requirement file regenerated with the command in its header.
- CI: one stable required check per versioned matrix.

## [0.0.75] - 2026-10-27

Released in lockstep with `pain001` 0.0.75. The parser is unchanged:
this release moves the Python floor to 3.11 with the rest of the suite
and clears an advised filelock from the audit tree.

### Security

- `requirements/audit.txt` pinned filelock 4.1.0 for Python 3.10
  (GHSA-9vhv-jxww-xfm5, GHSA-567q-5qvw-pf92, GHSA-v4x8-3wr5-3wq8), which
  pip-audit on 3.12 skipped because of its marker. `audit.in` now floors
  `filelock >= 4.2.1`, and with the 3.10 entries gone the tree pins
  4.2.4.

### Removed

- Python 3.10 support. The floor is 3.11 (`requires-python = ">=3.11"`),
  the pain001 suite's decision for 0.0.75: 3.10 reaches end of life in
  October 2026, and current hypothesis releases need 3.11, which broke
  Dependabot's resolver for siblings on a 3.10 floor. CI tests 3.11 to
  3.14; ruff and mypy target 3.11; the 3.10 classifier, the `tomli`
  backport and the 3.10 branch in `scripts/check_suite_consistency.py`
  are gone, and `make pip-compile` compiles for 3.11 (only the packages
  for 3.10 leave). pip keeps 3.10 users on pain001-loader-mt101 0.0.74.

### Fixed

- The GitHub release that `release.yml` creates is titled
  `pain001-loader-mt101 X.Y.Z`, as the suite's release invariants
  require. `action-gh-release` was given no name, so it used the bare
  tag (`v0.0.74`), which was corrected by hand after publishing.

### Changed

- ruff 0.17.2 in the lint tree (Dependabot #30) and the GitHub Actions
  group's five updates (#31).

## [0.0.74] - 2026-10-21

Released in lockstep with `pain001` 0.0.74, the family's convergence
release (this package skips 0.0.73, which `pain001-mcp` published
alone). Two parser fixes change what `parse_mt101` accepts; everything
else is supply chain, CI and documentation.

### Security

- **An unterminated block-4 opener no longer costs quadratic time**
  (CWE-1333). `parse_mt101` found the `{4:...-}` envelope with a lazy
  regular expression, so each `{4:` without a closing `-}` made the
  search scan to the end of the text again: 120 KB of `{4:` took about
  110 seconds before the input was rejected. The envelope is now found
  in one pass, with the same result on every input. Every release up to
  0.0.72 is affected.

### Fixed

- `:30:` dates that do not exist are rejected with a `ValueError` naming
  `:30:`. `000000` used to come back as `2000-00-00` and `260230` as
  `2026-02-30`.
- `:32B:` amounts outside the SWIFT form are rejected with a
  `ValueError` naming `:32B:`. **Behaviour change:** an amount with a
  dot (`EUR1.234`, `EUR1000.50`) used to be read as a decimal point and
  is now refused, because SWIFT amounts never carry one; `1,2,3` and a
  bare `,` now raise the documented error instead of float's own; an
  amount over 15 characters (SWIFT `15d`), which could become an
  infinite amount, is refused.
- `scripts/check_suite_consistency.py` compares the tree with this
  package's own release on PyPI instead of the core's.
- `examples/01_minimal_parse.py` no longer prints names, IBANs and BICs
  (CodeQL `py/clear-text-logging-sensitive-data`); it lists the party
  keys with their values redacted.
- `CITATION.cff` states the licence as CFF 1.2.0 requires (`Apache-2.0`
  and `MIT`, either at the user's option); the SPDX expression it held
  did not validate.

### Changed

- `pain001 >= 0.0.74, < 1`, in `pyproject.toml` and every
  `requirements/*.in`.
- Every CI install is hash-pinned from `requirements/*.txt` (OpenSSF
  Scorecard Pinned-Dependencies), and the release build runs with
  `--no-isolation` from the pinned build tree. `certifi` is floored at
  2026.10.19 (GHSA-6q48-6c7w-9gw2) in the tooling trees that resolve it.
- New CI gates: `pip-audit` over every requirements file, complexity
  ceilings against `complexity-baseline.json` (empty: `parse_mt101` and
  `_parse_transaction` were split under the 60-line ceiling, with no
  change in output), Atheris fuzzing (`fuzz/`) and Hypothesis fuzzing in
  the test suite, mypy `--strict` over `scripts/`, and
  `scripts/verify_versions.py` ("Version sources agree"), which fails
  when any restatement of the version, or the `pain001` floor, differs
  from `pyproject.toml`.
- The README follows the family template, with a demo
  (`.github/demo.gif`, rendered by `make demo`), and its License section
  now states the dual `Apache-2.0 OR MIT` grant instead of Apache-2.0
  alone. New `docs/COMPARISON.md` and `docs/POLICIES.md`;
  `docs/benchmarks.md` is now `docs/BENCHMARKS.md` with a fresh run.
- Every page of the documentation site links the author from its
  copyright line.
- Since 0.0.72 on `main`: the sequence-B override test uses a mod-97
  valid IBAN and real BICs, every SPDX header states `Apache-2.0 OR MIT`,
  `make format` and `make lint` run ruff as CI does, and seven GitHub
  Actions were updated.

## [0.0.72] - 2026-09-28

Aligns the `pain001` suite on `0.0.72`, the core's coordinated release:
ISO 20022 schemas and Schematron validation rules, SLSA level 3 provenance
attestations, and dependency updates. Nothing in this package changed.

### Changed

- Version aligned to `0.0.72` across all `pain001` packages.
- The README and the documentation index link
  [What is pain.001?](https://pain001.com/pain-001/), an explainer of the
  target message's structure and versions.

## [0.0.71] - 2026-09-26

Aligns the `pain001` suite on `0.0.71`, the core's coordinated release:
request-local CEL policy rules, review-only correction suggestions,
explicit SFTP upload delivery, and release artifact inspection.
Nothing in this package changed.

### Changed

- Version aligned to `0.0.71` across all five `pain001` packages.
- `SECURITY.md`'s supported-version table follows the bump.

## [0.0.70] - 2026-09-13

Aligns the `pain001` suite on `0.0.70`: the core's rail rules now read the
CSV pipeline's column names, and its optional dependencies load on use
rather than on import. Nothing in this package changed.

### Changed

- Version aligned to `0.0.70` across all five `pain001` packages.
- `SECURITY.md`'s supported-version table follows the bump.

## [0.0.69] - 2026-09-12

Aligns the `pain001` suite on `0.0.69`, the core's third example-corpus
release: the tier 2 and 3 market packs, the CSV pipeline extension and
the pain.001 twin foundation (lossless ISO JSON twins with their
schemas). Nothing in this package changed.

### Changed

- Version aligned to `0.0.69` across all five `pain001` packages.
- `SECURITY.md`'s supported-version table follows the bump.

## [0.0.68] - 2026-09-12

Aligns the `pain001` suite on `0.0.68`, the core's second example-corpus
release: the tier-1 market packs (UK, SEPA core, US, CH, SE), coverage
files named by recipe and focus, and the tooling to apply a bank's own
guideline privately. Nothing in this package changed.

### Changed

- Version aligned to `0.0.68` across all five `pain001` packages.
- `SECURITY.md`'s supported-version table follows the bump.

## [0.0.67] - 2026-09-12

Aligns the `pain001` suite on `0.0.67`, the core's first example-corpus
release: validated pain.001 example files per country and rail with
their provenance, and the schema coverage sets. Nothing in this package
changed.

### Changed

- Version aligned to `0.0.67` across all five `pain001` packages.
- `SECURITY.md`'s supported-version table follows the bump.

## [0.0.66] - 2026-09-12

Aligns the `pain001` suite on `0.0.66`, the core release that adds
cross-record duplicate detection, the `/api/v1/ui` dashboard, GPG
flags and OpenTelemetry spans. Nothing in this package changed.

### Changed

- Version aligned to `0.0.66` across all five `pain001` packages.
- `SECURITY.md`'s supported-version table follows the bump.

## [0.0.65] - 2026-08-29

Aligns the `pain001` suite on one version number, and adds the gates this
repository was missing.

### Added

- `benches/bench_parse_mt101.py`. MT101 genuinely batches - sequence B
  repeats once per instruction - so unlike the MT103 loader there is a
  real scaling axis, and it is the one a payroll run moves along. Cost
  is linear across ten to five thousand instructions (exponent 1.03,
  roughly 6-8 µs each).
- The benchmark prints the **record count** beside the timings. A loader
  that silently stopped after the first instruction would show a falling
  µs/txn as the input grew - batching to read, dividing by work never
  done in fact. The sibling `pain001-loader-mt103` behaves exactly that
  way because an MT103 carries one transfer, and the two are easy to
  assume alike.
- `docs/benchmarks.md`, `CONTRIBUTING.md`.
- `scripts/check_suite_consistency.py` and a scheduled `Suite
  Consistency` workflow comparing this tree, and every published member,
  against PyPI.
- `tests/test_suite_conformance.py`, the shared suite conformance gate.

### Changed

- Version aligned to `0.0.65` across all five `pain001` packages, which
  had drifted to `0.0.62`, `0.0.64`, `0.0.63`, `0.0.62` and `0.0.63`.
- `SECURITY.md`'s supported-version table follows the bump.

## [0.0.62] - 2026-08-21

### Added

- **Benchmarks for the block-4 wire format and field-dense
  transactions.** The 0.0.61 set measured one shape: a bare field list
  with a uniform transaction. Banks send that list wrapped in
  `{1:...}{2:...}{4: ... -}`, which is the only thing that exercises
  `_unwrap_block4` - previously unbenchmarked. Measured at 1.10x a bare
  list.

  `_lookup` searches tag by tag, so the risk is it going quadratic in
  the number of fields present, which uniform fixtures cannot show. A
  transaction carrying every optional field costs 1.10x a minimal one.

- **`ruff format --check` in CI**, which `pain001-loader-xlsx` already
  enforced and this repo did not. Four files had drifted out of format
  with nothing configured to notice - the same shape of gap as a
  lockfile nobody installs from.

## [0.0.61] - 2026-08-20

Suite release with `pain001` 0.0.61. No change in this package.

The core's 0.0.61 is a performance release - libxml2 XSD validation and
a fix for quadratic CSV diagnostics - and neither touches the MT101
parser, which does its own parsing and does not go through either path.
The version moves because every member of the suite ships the same
number.

## [0.0.60] - 2026-08-20

Version-alignment release. No public API change and no change to the
MT101 -> pain.001 mapping.

### Changed

- **Joined the suite's single version line**, `0.0.2` -> `0.0.60`.
  Every package in the `pain001` suite now ships the same version
  number, so there is no compatibility table to consult. This package
  had been numbered independently and reached `0.0.2` against a `0.0.60`
  core; both were defensible under the previous policy, but a user could
  not tell that apart from drift. Versions advance in `0.0.1` steps from
  here and stay on the `0.0.x` line - `0.1.0` follows `0.0.999`.

  `0.0.3` through `0.0.59` were never released for this package and
  never will be.

### Added

- **Benchmarks and a scaling guard** (`tests/test_benchmarks.py`), run
  in CI with results kept as an artifact. The guard compares the parser
  against itself at 1000 and 4000 transactions rather than using a
  wall-clock threshold, so it is independent of runner speed; it was
  checked against the failure it exists for by injecting a
  per-transaction rescan, which moves the ratio to 11.3x against a
  ceiling of 8.

## [0.0.2] - 2026-07-18

### Changed

- Require `pain001 >= 0.0.55, < 1` (was `>= 0.0.53, < 1`) to propagate a
  security fix released in the `pain001` core library. No API or mapping
  changes in this loader.

## [0.0.1] - 2026-07-12

### Added

First release of `pain001-loader-mt101`, a SWIFT MT101 → ISO 20022
pain.001 converter and the second deliverable of the MT→MX converter
project (after
[`pacs008-loader-mt103`](https://github.com/sebastienrousseau/pacs008-loader-mt103)).
Companion to the
[`pain001`](https://github.com/sebastienrousseau/pain001) core library.

Public API: a single function `parse_mt101(text)` that returns a
`list[dict]` - one record per sequence-B transaction - whose keys are
exactly the flat-record fields `pain001` validates against the
`pain.001.001.09` JSON schema, so the records feed straight into
pain.001 generation.

#### Mapped MT101 fields

- `:20:` Sender's Reference → `id` + `payment_information_id`
- `:30:` Requested Execution Date → `requested_execution_date` + `date`
  (SWIFT sliding year window; `YYMMDD` → `YYYY-MM-DD`)
- `:21:` Transaction Reference (seq B) → `payment_id`
- `:32B:` Currency + Amount (seq B) → `currency` + `payment_amount`
  (SWIFT comma-decimal handled; no value date, unlike MT103 `:32A:`)
- `:50a:` Ordering Customer → `debtor_name`, `debtor_account_IBAN`,
  `initiator_name`
- `:52a:` Account Servicing Institution → `debtor_agent_BIC`
- `:57a:` Account With Institution (seq B) → `creditor_agent_BIC`
- `:59a:` Beneficiary (seq B) → `creditor_name`, `creditor_account_IBAN`
- `:70:` Remittance Information (seq B) → `remittance_information`
- `:71A:` Details of Charges (seq B) → `charge_bearer`
  (`OUR`→`DEBT`, `BEN`→`CRED`, `SHA`→`SHAR`)
- Message-level: `nb_of_txs` = count of sequence-B blocks, `ctrl_sum` =
  total of all amounts
- Synthesised defaults: `payment_method` = `TRF`, `batch_booking` =
  `False`, `service_level_code` = `SEPA`, `charge_bearer` fallback =
  `SLEV`, `remittance_information` fallback = `NOTPROVIDED`

#### Quality gates

- 100% line + branch coverage enforced via `--cov-fail-under=100`.
- 100% docstring coverage enforced via `interrogate`.
- Type-checked with `mypy --strict`; linted with `ruff`; formatted
  with `black`.
- Parsed records are verified schema-valid against the real `pain001`
  `SchemaValidator("pain.001.001.09")` in the test suite.

[0.0.2]: https://github.com/sebastienrousseau/pain001-loader-mt101/releases/tag/v0.0.2
[0.0.1]: https://github.com/sebastienrousseau/pain001-loader-mt101/releases/tag/v0.0.1
