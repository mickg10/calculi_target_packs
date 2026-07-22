# Matrix-free payloaded transfer Generation-7 terminal-RED snapshot

This is the immutable continuation pack for
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
Generation-7 response-blind execution repair, dual-platform freeze,
marker-free p035/p030 preflight, and terminal prefix of the frozen P1A
setup/RHS census.

Generation 7 corrected the two Generation-6 execution defects without changing
the candidate family or any numerical threshold. Its production-size RHS
audit is analytic and deterministic across macOS and Linux, and a failed
six-field setup writes every per-level metric before returning. Both platforms
passed native, sanitizer/leak, and recursive-clean-copy contract checks. The
pointer-free package itself passes `238/238` tests natively and `238/238` from
a recursive manifest-only copy.

P1A stopped exactly at case four of ten. Both Generation-2 baseline mass
variants and structure-only `h0.70/d3/k20` are GREEN. Distributed `0.372 kg`
`h0.70/d3/k20` is RED solely because its level-0 mass Galerkin relative value
is `2.32119363768037e-12`, above the frozen `2e-12` limit. It returned before
RHS allocation, configuration, operator/preconditioner application, or PCG.
Peak prefix RSS was `2,490,826,752` bytes, persistent state was
`1,995,736,395` bytes, and swaps were zero. This is not a RAM or convergence
failure.

Fetch and verify the content-addressed archive plus the two unchanged p010
input objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v7-20260721
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_generation7_execution_repair_red_wip_20260721 \
  --dest downloads --extract
```

Then run only the no-heavy-work verification:

```sh
cd downloads/matrix_free_payloaded_transfer_generation7_execution_repair_red_wip_20260721
./scripts/build.sh --test
./scripts/audit_package.sh --out /tmp/matrix_free_transfer_package_audit.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
python3 -m json.tool \
  reference/t5_generation7_p1a_terminal_red_evidence_20260721.json
python3 -m json.tool \
  reference/t5_generation7_p1a_terminal_red_audit_20260721.json
```

Do not rerun or complete P1A and do not attempt P1B. The four markers are
permanent, six later cases are deliberately absent, and any correction needs a
new response-blind generation. Exact identities, claims, and non-claims are
authoritative in `manifest.json`.
