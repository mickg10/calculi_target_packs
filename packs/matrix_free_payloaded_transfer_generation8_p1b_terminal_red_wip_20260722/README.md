# Matrix-free payloaded transfer Generation-8 P1B terminal-RED snapshot

This immutable continuation pack captures
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
complete response-blind Generation-8 p035 P1B fixed-action screen.

All ten one-shot cases are internally valid and swap-free, but no candidate
passes the two frozen convergence gates. The terminal decision is
`RED_P1B_NO_CANDIDATE_P2_LOCKED`; P1B cannot be rerun and P2 is not
authorized. This is a preserved negative result, not a solver release.

Fetch and verify the exact archive plus the unchanged p010 objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v11-20260722
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_generation8_p1b_terminal_red_wip_20260722 \
  --dest downloads --extract
```

Then run only the no-heavy-work verifier and inspect the terminal records:

```sh
cd downloads/matrix_free_payloaded_transfer_generation8_p1b_terminal_red_wip_20260722
python3 source/generation8_p1b_terminal_preservation.py verify
python3 -m json.tool \
  runs/t5_generation8_p1b_v1/p1b_fixed_screen_prefix_audit.json
python3 -m json.tool \
  runs/t5_generation8_p1b_v1/p1b_fixed_screen_full_grid_audit.json
python3 -m json.tool \
  reference/t5_generation8_p1b_terminal_audit_20260722.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
```

The `h1.20` family reduced p035 persistent/peak memory to about
`1.187/1.654 GB`, but every candidate was 1.47-1.57 times worse than its
matching Generation-2 baseline in the controlling residual. More GPU can
only shorten fixed action time; it cannot promote this rejected mathematics.

Never remove or rewrite a P1B marker, rerun a case, launch P2, or interpret
this p035 synthetic screen as p010 RAM, physical transfer, GPU/Metal, T5, or
product authority. Exact identities, claims, and non-claims are authoritative
in `manifest.json`.
