<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Verifying a pain001-loader-mt101 release

Every release is built in GitHub Actions from an SSH-signed tag and carries
SLSA Build Level 3 provenance, keyless Sigstore signatures and SBOMs.

## 1. Verify the signed git tag

```bash
git clone https://github.com/sebastienrousseau/pain001-loader-mt101
cd pain001-loader-mt101
git config gpg.ssh.allowedSignersFile KEYS.asc
git verify-tag v0.0.97
```

## 2. Verify SLSA build provenance

```bash
pip download pain001-loader-mt101==0.0.97 --no-deps -d dist/
shasum -a 256 dist/*
gh attestation verify dist/pain001_loader_mt101-0.0.97-py3-none-any.whl \
  --repo sebastienrousseau/pain001-loader-mt101
```

## 3. Verify keyless Sigstore signatures

```bash
cosign verify-blob \
  --signature pain001_loader_mt101-0.0.97-py3-none-any.whl.sig \
  --certificate pain001_loader_mt101-0.0.97-py3-none-any.whl.pem \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  --certificate-identity-regexp "https://github.com/sebastienrousseau/pain001-loader-mt101/.github/workflows/release.yml@refs/tags/v.*" \
  dist/pain001_loader_mt101-0.0.97-py3-none-any.whl
```

## 4. Inspect CycloneDX and SPDX SBOMs

Each release attaches `pain001-loader-mt101-v<version>.cdx.json` and
`pain001-loader-mt101-v<version>.spdx.json`.
