# Matrix-free payloaded transfer Generation-8 P1B preparation snapshot

This immutable continuation pack captures
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
separately response-blind Generation-8 P1B preparation chain completed GREEN.

Nothing numerical ran in P1B. The pack freezes a non-launching controller and
an exact logical ledger for five methods, two p035 mass variants, and nine
fixed-budget solves per case: 90 future positive-pencil solves in total. It
also freezes all operation counts, resource limits, continuation gates, and
promotion ordering inherited from Generation 6.

Fetch and verify the content-addressed archive plus the unchanged p010 input
objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v10-20260722
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_generation8_p1b_preparation_green_wip_20260722 \
  --dest downloads --extract
```

Then run only the no-heavy-work verification and inspect the preparation
status/audits:

```sh
cd downloads/matrix_free_payloaded_transfer_generation8_p1b_preparation_green_wip_20260722
./scripts/build.sh --test
./scripts/audit_package.sh --out /tmp/matrix_free_transfer_package_audit.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
./scripts/run_t5_generation8_p1b_preparation.sh status
python3 -m json.tool \
  reference/t5_generation8_p1b_preparation_plan_audit_20260722.json
python3 -m json.tool \
  reference/t5_generation8_p1b_launch_ledger_audit_20260722.json
```

Do not create a P1B marker or launch a ledger case. Do not rerun P1A, inspect
p030/p010, or evaluate forcing, response, GPU, or Metal work from this
snapshot. Exact identities, claims, and non-claims are authoritative in
`manifest.json`.
