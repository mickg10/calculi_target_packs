# Matrix-free payloaded transfer block-Schwarz snapshot

This is the immutable continuation pack for
`ccx_optimize/repro_cases/matrix_free_payloaded_transfer_20260716` after the
generation-2 exact local block-Schwarz investigation.

The practical result has two parts:

- p010 local-factor/topology storage is GREEN for the complete
  `134,508,819`-equation structure and exact `0.372 kg` distributed-payload
  control, with only `759.72/768.54 MB` complete smoother-persistent storage,
  `1.328/1.705 GB` measured peak RSS, and zero swaps;
- the sole preregistered `200 Hz` Stage-1 response is RED at
  `1.7591764982707637e-6` true residual after 240 iterations versus `1e-8`.
  Its algebra, backward error, performance, and memory pass, but its unchanged
  coarse space converges too slowly.

This means RAM is no longer the local-factor blocker. The next mathematical
step is a richer elastic/rigid near-nullspace coarse space, deflation, or a
bounded block-Krylov correction under a new response-blind plan—not an
identical rerun or a relaxed gate. Coarse solves took about `29.128 s` of the
`38.366 s` solve, so more GPU alone cannot fix the observed failure.

Fetch and verify all three content objects:

```sh
git clone https://github.com/mickg10/calculi_target_packs.git
cd calculi_target_packs
git checkout packs-v3-20260720
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 scripts/fetch_pack.py \
  matrix_free_payloaded_transfer_block_schwarz_wip_20260720 \
  --dest downloads --extract
```

The fetcher verifies compressed and decompressed SHA-256/byte identities for
the archive, VXM model, and payload sidecar. It extracts only the source tar.
To reproduce the response-free p010 storage audit, decompress the two input
objects and pass their paths explicitly:

```sh
zstd -dc downloads/sha256-1515b4d2b1385a5303ffbe65b22094a298f7e156c709ac65b3328894cf63679a.row681_v18b_p010_structure_model.vxm.zst \
  > /tmp/row681_v18b_p010_structure_model.vxm
zstd -dc downloads/sha256-397fb88719d1e041e628bb001f1dd98a251fe7bbb403441aa8b31126609ded8f.row681_v18b_p010_lands_0p372kg.sidecar.zst \
  > /tmp/row681_v18b_p010_lands_0p372kg.sidecar
cd downloads/matrix_free_payloaded_transfer_block_schwarz_wip_20260720
./scripts/build.sh --test
./scripts/audit_package.sh --out /tmp/matrix_free_transfer_package_audit.json
./scripts/write_manifest.sh --check
MODEL=/tmp/row681_v18b_p010_structure_model.vxm \
PAYLOAD=/tmp/row681_v18b_p010_lands_0p372kg.sidecar \
  ./scripts/run_p010_schwarz_topology.sh all
```

Run the p010 audit only on a quiet host. It assembles no forcing and evaluates
no frequency response. Do not run the block-Schwarz Stage-1 response again:
the included durable marker makes the launcher refuse with exit `78`, as
required. The exact archive/object identities, release tag, claims, and
non-claims are authoritative in `manifest.json`.
