# Matrix-free payloaded transfer Generation-8 P1A GREEN snapshot

This immutable continuation pack captures
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
separately preregistered Generation-8 p035 P1A setup/RHS/resource census.

All ten one-shot cases are GREEN and permanently consumed. Every native run
returned zero, all 30 RHS audits passed, every required internal/shadow
mass-Gram audit passed, and swaps were zero. The `h1.20` family uses roughly
`0.846/0.857 GB` persistent and `1.473/1.483 GB` peak bytes for structure and
distributed mass, substantially less than the `h0.70` resource control.

P1A did not apply a preconditioner or operator and ran no PCG. It therefore
does not select a degree or condition number and does not promote T5. Only a
separately response-blind P1B preparation/preregistration may follow.

Fetch and verify the content-addressed archive plus the unchanged p010 input
objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v9-20260722
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_generation8_p1a_green_wip_20260722 \
  --dest downloads --extract
```

Then run only the no-heavy-work verification:

```sh
cd downloads/matrix_free_payloaded_transfer_generation8_p1a_green_wip_20260722
./scripts/build.sh --test
./scripts/audit_package.sh --out /tmp/matrix_free_transfer_package_audit.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
python3 -m json.tool \
  runs/t5_generation8_p1a_v1/p1a_setup_rhs_prefix_audit.json
```

Do not rerun P1A or remove any marker. Do not launch P1B, inspect p030/p010,
or evaluate forcing, response, GPU, or Metal work from this snapshot. Exact
identities, claims, and non-claims are authoritative in `manifest.json`.
