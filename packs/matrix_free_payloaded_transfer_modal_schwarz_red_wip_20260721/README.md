# Matrix-free payloaded transfer modal-Schwarz RED snapshot

This is the immutable continuation pack for
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
generation-3 modal-deflated symmetric block-Schwarz experiment.

The mathematical action was

```text
F + F^T - F^T P F + (I - F^T P) C_m (I - P F)
```

with `P = K + omega^2 M`, the first 256 frozen modes through
`259.55871286117815 Hz`, and the already-audited exact local block-Schwarz
action `F`. A nontrivial dense oracle proves the composed action is symmetric,
positive, and implemented as preregistered.

The production-scale observation is nevertheless decisively RED. The single
authorized X-axis solve at `200 Hz` reached true residual
`1.4585006059142965e-4` after 240 iterations against the unchanged `1e-8`
gate. It used `2,731,954,176` peak resident bytes and zero swaps, but converged
about `82.9x` worse than generation 2. Of `168.104 s` solver time, about
`158.857 s` was spent in dense modal prolongation/restriction. A faster GPU
could reduce that GEMV time, but it cannot repair the convergence failure.

Fetch and verify the content-addressed archive plus the two reused p010 input
objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v4-20260721
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_modal_schwarz_red_wip_20260721 \
  --dest downloads --extract
```

Then run only the no-heavy-work verification:

```sh
cd downloads/matrix_free_payloaded_transfer_modal_schwarz_red_wip_20260721
./scripts/build.sh --test
./scripts/audit_package.sh --out /tmp/matrix_free_transfer_package_audit.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
```

The archive was independently clean-extracted on Linux x86_64 and passed
`185/185` tests in its extracted tree and `185/185` again in the recursive
clean copy. The consumed launcher is intentionally inert:

```sh
./scripts/run_t5_modal_schwarz_pilot.sh stage1
test "$?" -eq 78
```

Do not remove the marker or run Stage 2. The next valid response needs new
response-blind mathematics—smoothed aggregation or energy-minimizing elastic
near-nullspace is the current direction—not a rerun, a relaxed tolerance, or
more GPU applied to the rejected modal projector. Exact identities, claims,
and non-claims are authoritative in `manifest.json`.
