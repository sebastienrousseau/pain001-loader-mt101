<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# pkg/

Distribution channels for `pain001-loader-mt101`.

| Format | Status | Where |
| :--- | :--- | :--- |
| PyPI wheel and sdist | Shipped on every signed tag via OIDC trusted publishing, SLSA provenance and SBOMs | `.github/workflows/release.yml` |
| Unix staged licence/wheel tree | Supported via `make DESTDIR=... install` | `GNUmakefile` |
| Container image | Not applicable: pure-Python library with no server or CLI | [`docs/packaging.md`](../docs/packaging.md) |
| Standalone static (`musl`) binaries | Not applicable: pure-Python library | [`docs/packaging.md`](../docs/packaging.md) |
| deb, rpm, Homebrew, AUR, Nix | Not maintained upstream; Repology tracks zero distros today | [`docs/packaging.md`](../docs/packaging.md) |

- [`VERIFY.md`](VERIFY.md): verify signed tags, wheels, SLSA provenance,
  Sigstore signatures and SBOMs.
- [`docs/packaging.md`](../docs/packaging.md): maintainer notes (licence grant,
  toolchain floor, pin model, reproducible builds, offline tests).
