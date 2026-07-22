# Matrix-free payloaded transfer Generation-8 P0 GREEN snapshot

This is the immutable continuation pack for
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
Generation-8 dual-platform freeze and the single marker-free p035/p030 P0
observation.

P0 is GREEN and immutable. The real Linux run matched the complete SHA-256
identity of both model files and both payload files, matched both native raw
headers, used `4,575,232` bytes peak RSS, swapped zero bytes, and created no
Generation-8 markers. It performed no topology, hierarchy, operator,
preconditioner, Krylov, forcing, transfer, target response, p010, GPU, or
Metal work. The macOS attempt correctly refused before input open because
free disk was below the frozen 64 GiB floor; this was an orchestration refusal,
not a numerical failure.

The post-observation lock makes the P0 result and production launcher
immutable and forbids a rerun. The packaged live tree and its recursive clean
copy each pass `266/266` tests. The pointer-free staging tree independently
repeated both passes before the manifest-only archive was built twice with
byte-identical output.

Fetch and verify the content-addressed archive plus the two unchanged p010
input objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v8-20260722
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_generation8_p0_green_wip_20260722 \
  --dest downloads --extract
```

Then run only the no-heavy-work verification:

```sh
cd downloads/matrix_free_payloaded_transfer_generation8_p0_green_wip_20260722
./scripts/build.sh --test
./scripts/audit_package.sh --out /tmp/matrix_free_transfer_package_audit.json
./scripts/write_manifest.sh --check
./scripts/verify_release.sh
python3 -m json.tool reference/t5_generation8_anchor_preflight_20260722.json
python3 -m json.tool reference/t5_generation8_anchor_preflight_audit_20260722.json
python3 -m json.tool reference/t5_generation8_p0_packaging_audit_20260722.json
```

Do not rerun P0 or launch P1A. P1A may only be prepared under a new,
response-blind preregistration; p030 topology, p010 work, forcing, response,
GPU/Metal, and every later gate remain locked. Exact identities, claims, and
non-claims are authoritative in `manifest.json`.
