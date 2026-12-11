<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Packaging notes for distribution maintainers

This page is for people packaging `pain001-loader-mt101` for a Linux or BSD
distribution or an internal package index. End users install from PyPI; see the
README.

## Licence grant

Dual-licensed `Apache-2.0 OR MIT` at your option. Source and wheel
distributions include `LICENSE`, `LICENSE-APACHE` and `LICENSE-MIT`, and every
source file carries an SPDX header.

## Minimum toolchain policy

Python 3.11 or newer; full policy in [`POLICIES.md`](POLICIES.md). Pure Python
with Hatchling (`hatchling >= 1.21`) as the PEP 517 build backend and one
runtime dependency (`pain001 >= 0.0.97, < 1`). Standalone static (`musl`)
binaries are not applicable because this package is a pure-Python library with
no CLI binary.

## Dependency pin model

- `pyproject.toml` declares `pain001 >= 0.0.97, < 1` as the sole runtime
  requirement.
- `requirements/*.txt` are hash-pinned (`pip install --require-hashes`) from
  `requirements/*.in` via `uv pip compile --generate-hashes` and audited on
  every push with `pip-audit`.
- `dependency-baseline.json` and `scripts/check_dependencies.py` enforce a
  non-increasing third-party dependency count in `make check`.

## Building from source and staged installation

```bash
git clone https://github.com/sebastienrousseau/pain001-loader-mt101
cd pain001-loader-mt101
git checkout v<version>          # signed tag; verify against KEYS.asc
python3 -m build --no-isolation  # produces dist/*.whl and dist/*.tar.gz
```

Reproducibility is verified in CI via `make reproducible`
(`scripts/check_reproducible.py`), building wheel and sdist twice under
`SOURCE_DATE_EPOCH` and `PYTHONHASHSEED=0` and comparing SHA-256 digests.

`GNUmakefile` supports `PREFIX` (default `/usr/local`) and `DESTDIR` staging of
built distributions and licence texts for downstream packaging recipes:

```bash
make DESTDIR=/tmp/stage PREFIX=/usr install
```

## Offline test execution

With `pain001` and `pytest` available in the build environment:

```bash
pytest --no-cov -q
```

Every test, Hypothesis property check and `fuzz/corpus/` regression replay runs
offline on synthetic MT101 fixtures.

## Signature and provenance verification

Tags are SSH-signed (`KEYS.asc`), and GitHub Releases attach keyless Sigstore
signatures (`.sig` / `.pem`), SLSA Build Level 3 provenance and SPDX and
CycloneDX SBOMs. See [`pkg/VERIFY.md`](../pkg/VERIFY.md) for commands.

## Distribution status and Repology

`pain001-loader-mt101` is distributed as a universal Python wheel and sdist on
PyPI. Because it is a library plugin with no standalone executable, upstream
does not ship a container image or native deb, rpm, Homebrew, AUR or Nix
packages, and Repology currently lists zero distro packages for it.
