# Matrix-free payloaded transfer coarse-polynomial terminal-RED snapshot

This is the immutable continuation pack for
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
Generation-6 dual-platform pre-observation verification, marker-free p035/p030
anchor preflight, and consumed ten-case p035 P1 screen.

The response-blind candidates keep six elastic rigid fields, exact-adjoint
Galerkin transfers, terminal exact LDLT, and fine local block Schwarz. Their
coarse smoother is a frozen Chebyshev error polynomial derived from the
rigorous block-row spectral bound. The exact dense-action and independent
Lanczos/Ritz oracles are GREEN, and both supported platforms passed `223/223`
tests natively and in recursive clean copies before observation.

The production decision is nevertheless terminal RED before the first PCG
iteration. All ten P1 markers were consumed once and every native process
returned `1`. Six cases failed the production-size Rademacher unit-norm guard;
the four distributed six-field cases failed their generic response-blind setup
gate before emitting the individual predicate. No final JSONL, residual,
candidate comparison, selection, p010 work, or target response exists.
Maximum setup RSS was `3,180,249,088` bytes, maximum emitted persistent state
was `2,446,121,055` bytes, and swaps were zero.

Fetch and verify the content-addressed archive plus the two unchanged p010
input objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v6-20260721
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_coarse_polynomial_red_wip_20260721 \
  --dest downloads --extract
```

Then run only the no-heavy-work verification:

```sh
cd downloads/matrix_free_payloaded_transfer_coarse_polynomial_red_wip_20260721
./scripts/build.sh --test
./scripts/audit_package.sh --out /tmp/matrix_free_transfer_package_audit.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
python3 -m json.tool \
  reference/t5_generation6_p1_terminal_red_evidence_20260721.json
python3 -m json.tool \
  reference/t5_generation6_p1_terminal_red_audit_20260721.json
```

Do not run the Generation-6 launcher's `p1`, `p2`, `selection`, or `p3`
commands; do not recreate markers or use another platform binary to bypass the
consumed screen. Any correction requires a new response-blind generation.
Exact identities, claims, and non-claims are authoritative in `manifest.json`.
