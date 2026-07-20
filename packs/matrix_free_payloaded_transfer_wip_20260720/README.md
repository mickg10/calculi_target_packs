# Matrix-free payloaded transfer T5 Stage-1 snapshot

This is the portable continuation pack for
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
first preregistered full-model shifted V-cycle pilot.

The archive is useful as a reproducible engineering handoff:

- T0-T4 are green and current;
- a clean archive extraction builds and passes all 158 packaged tests;
- the T5 Stage-1 result is recorded honestly as accuracy-red;
- the next mathematics is a newly preregistered local aggregate
  block-Cholesky or overlapping-Schwarz preconditioner, not a relaxed gate;
- mutable runs and large replaceable numerical streams are excluded.

Fetch and verify it from a clone of this registry:

```sh
python3 scripts/fetch_pack.py matrix_free_payloaded_transfer_wip_20260720 \
  --dest downloads --extract
cd downloads/matrix_free_payloaded_transfer_wip_20260720
./scripts/build.sh --test
./scripts/audit_package.sh \
  --out /tmp/matrix_free_payloaded_transfer_package_audit.json
./scripts/write_manifest.sh --check
```

The compressed object SHA-256, normalized unpacked-tar SHA-256, byte counts,
and exact release tag are authoritative in `manifest.json`. The source
package's live registry pointer is excluded by design so that the archive and
registry commit form an acyclic identity chain.
