# Matrix-free payloaded transfer Generation-9 p035 terminal-GREEN snapshot

This immutable continuation pack captures
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
complete response-blind Generation-9 p035 whole-action polynomial screen.

Both frozen candidates pass the p035 convergence, relative-performance,
memory, wall-time, and zero-swap gates. Degree 3 ranks first, followed by
degree 2. The exact decision is
`GREEN_G9_P035_CANDIDATE_FOR_NEW_P030_PLAN`: it permits writing and auditing
a new p030 plan, but it does not permit p030 execution or any p010, forcing,
response, GPU/Metal, T5, or product claim.

Fetch and verify the exact source/evidence archive plus the unchanged p010
objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v12-20260722
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_generation9_global_polynomial_p035_green_wip_20260722 \
  --dest downloads --extract
```

Then inspect the terminal records and run the no-heavy-work verifier:

```sh
cd downloads/matrix_free_payloaded_transfer_generation9_global_polynomial_p035_green_wip_20260722
python3 -m json.tool \
  runs/t5_generation9_global_polynomial_p035_v1/generation9_p035_prefix_audit.json
python3 -m json.tool \
  runs/t5_generation9_global_polynomial_p035_v1/generation9_p035_full_grid_audit.json
python3 -m json.tool \
  reference/t5_generation9_global_polynomial_schwarz_terminal_audit_20260722.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
```

On Linux, provide the platform's CBLAS include and link flags if the build
cannot discover them automatically. The verifier selects the frozen native
fixtures for the host platform and restores the archived macOS fixture bytes
before checking or reconstructing the package.

Never rewrite or reuse a Generation-9 marker or raw record, rerun the p035
grid, or infer target-scale convergence from this calibration. Exact object
identities, claims, and non-claims are authoritative in `manifest.json`.
