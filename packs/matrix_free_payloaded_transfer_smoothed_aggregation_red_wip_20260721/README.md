# Matrix-free payloaded transfer smoothed-aggregation RED snapshot

This is the immutable continuation pack for
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
Generation-4 response-blind fixed-budget calibration.

The tested action was

```text
F + F^T - F^T A F + (I - F^T A) C (I - A F)
```

with the frozen local block-Schwarz action `F`, positive shifted operator
`A = K + omega^2 M`, connected void-preserving aggregates, three
translational coarse fields, optional scalar graph smoothing, and exact
Galerkin `Kc/Mc`. The complete dense oracle is symmetric, positive, and
matches the implementation near FP64 rounding.

The production decision is nevertheless RED. All 20 fixed-grid files and 180
deterministic p035/p030 solves completed, but no candidate met the frozen
residual and matching-memory gates. Generation 2's maximum residual is
`0.7594952932`; the tentative and three smoothed candidates range from
`0.8871670367` through `0.9895096898`. Maximum RSS was `1.486 GB`, maximum
complete persistent preconditioner state was `623.96 MB`, and swaps were zero.
No physical forcing, target dynamic operator, or transfer response was
evaluated.

Fetch and verify the content-addressed archive plus the two unchanged p010
input objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v5-20260721
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_smoothed_aggregation_red_wip_20260721 \
  --dest downloads --extract
```

Then run only the no-heavy-work verification:

```sh
cd downloads/matrix_free_payloaded_transfer_smoothed_aggregation_red_wip_20260721
./scripts/build.sh --test
./scripts/audit_package.sh --out /tmp/matrix_free_transfer_package_audit.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
python3 -m json.tool \
  reference/t5_smoothed_aggregation_fixed_budget_evidence_20260721.json
```

The archived tree passed `198/198` tests on Linux x86_64 and `198/198` again
in its recursive manifest-only clean copy. Its full fixed-grid evidence is
preserved in the nested deterministic archive under `reference/`.

Do not run the calibration launcher, recreate markers, or run qualification.
The fixed selection is null, so Generation-4 qualification, p010 storage, and
target response are forbidden. The next valid experiment needs a new
response-blind six-field elastic near-nullspace and symmetric multilevel
coarse-solve plan. Exact identities, claims, and non-claims are authoritative
in `manifest.json`.
