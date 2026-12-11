<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migration guide

This guide covers migrating legacy SWIFT MT101 Request for Transfer pipelines
to `pain001-loader-mt101` and upgrading across `0.0.x` suite releases.

## Migrating from custom regex or bespoke MT101 parsers

Ad-hoc MT101 scripts frequently fail on multi-line `:50a:` / `:59a:` address
blocks, sequence-B overrides of sequence-A ordering accounts, or malformed
SWIFT dates and amounts. Switching to `pain001-loader-mt101` replaces bespoke
parsing with one pure function:

```python
from pain001_loader_mt101 import parse_mt101

records = parse_mt101(raw_mt101_text)
```

Key differences to verify when replacing an internal script:

1. **Strict SWIFT date and amount validation**: since 0.0.74, impossible `:30:`
   calendar dates (such as `260230`) and `:32B:` amounts using a dot instead of
   a SWIFT decimal comma raise `ValueError` naming the field.
2. **One flat record per sequence-B transaction**: `nb_of_txs` and `ctrl_sum`
   are computed across the batch and attached to each returned record so the
   list passes straight into `pain001`'s schema validator and XML generator.
3. **Synthesised defaults**: `service_level_code` defaults to `"SEPA"`,
   `payment_method` to `"TRF"`, `batch_booking` to `False`, `charge_bearer` to
   `"SLEV"` when `:71A:` is absent, and `remittance_information` to
   `"NOTPROVIDED"` when `:70:` is absent. Override any of these keys on the
   returned dicts before XML generation when your bank profile differs.

## Migrating from MT103 tools

`mt103` on PyPI parses single-transfer customer credit messages (`MT103`),
which map to ISO 20022 `pacs.008`, not `pain.001`. Use `pain001-loader-mt101`
only for `MT101` Request for Transfer batches destined for `pain.001` customer
credit transfer initiation.

## Release-to-release upgrades (`0.0.x`)

`pain001-loader-mt101` ships in lockstep with `pain001`:

- Upgrade `pain001-loader-mt101` and `pain001` together (`pain001 >= <version>, < 1`).
- Any change to `parse_mt101`'s signature or to the record dictionary produced
  for a given MT101 message is treated as a breaking change and called out in
  [`CHANGELOG.md`](../CHANGELOG.md).
