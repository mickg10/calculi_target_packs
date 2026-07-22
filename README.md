# Calculi target packs

Content-addressed target and reproduction packs for the MickG10 CalculiX
optimization work. Git stores small manifests, documentation, and verifier
code. Large immutable objects live as GitHub Release assets so the source fork
does not accumulate multi-gigabyte inputs.

Repository: `https://github.com/mickg10/calculi_target_packs`

## Identity contract

Every pack has `packs/<pack-id>/manifest.json`. The manifest records each
object's:

- exact SHA-256 and byte count;
- immutable release tag and asset name;
- format, compression, role, and unpacked identity where applicable;
- source repository/branch/commit;
- verification command, claims, and explicit non-claims.

Release asset names begin with their full SHA-256. A mutable filename, branch,
or “latest” URL is never sufficient identity. `packs/index.json` binds each
pack ID to the SHA-256 of its manifest.

## Verify the registry

```sh
python3 scripts/rebuild_index.py --check
python3 scripts/verify_registry.py
python3 -m unittest discover -s tests
```

To verify already-downloaded release objects too:

```sh
python3 scripts/verify_registry.py --assets-dir downloads
```

## Fetch a pack

GitHub CLI must already be authenticated for private assets; public assets do
not require repository write access.

```sh
python3 scripts/fetch_pack.py row236_ttgmg_fine_v1 --dest downloads
```

The fetcher selects the exact release tag and asset name from the manifest,
then independently checks compressed byte count/SHA-256 and, whenever the
manifest supplies them, decompressed byte count/SHA-256. Tar extraction also
checks the recorded member count and rejects links, special files, duplicate
names, and path traversal. It never executes pack content. Use `--extract`
only for deterministic `.tar.zst` pack archives when the archive's normalized
top-level directory has no pre-existing files. Extraction creates that single
top-level directory directly under `<dest>`; it does not double-nest the pack.

## Adding a pack

1. Stage only the minimal reproducible inputs, scripts, and small evidence.
   Exclude build trees, live outputs, credentials, caches, and replaceable
   duplicate files.
2. Build deterministic archives with `scripts/build_archive.py`.
3. Name each release asset `sha256-<full digest>.<extension>`.
4. Write and validate `packs/<pack-id>/manifest.json`.
5. Run `scripts/rebuild_index.py`, `scripts/verify_registry.py`, and a clean
   download verification before publishing the pack reference elsewhere.

### Acyclic pointers for package snapshots

When the archived source package itself contains a registry-pointer file, that
pointer must be excluded from the archive it identifies. Otherwise the archive
hash would depend on a registry commit that cannot exist until after the hash
is known. Use this order:

1. stage the package without its live registry pointer;
2. build and upload the immutable SHA-addressed archive;
3. commit and tag the pack manifest and rebuilt index;
4. inject that exact commit/tag/object identity into the live source package
   and into release metadata.

The live pointer must record `registry_pointer_in_archive: false` and the exact
excluded path. Never try to find a self-referential hash or retarget an older
tag. A frozen predecessor pointer may remain in a later archive when a frozen
source lineage hashes it, provided it names only the predecessor, is described
as historical prerequisite evidence, and the later archive's own pointer is
written to a distinct excluded path after publication.

Registry v2 also completes the previously omitted decompressed byte count for
the frozen 0.35 mm payloaded deck. Its release object and both compressed and
decompressed SHA-256 identities are unchanged; this is additive manifest
metadata in the new commit, not a mutation of `packs-v1-20260719`.

The v2 view of the original transfer WIP manifest likewise corrects its
verification commands to build native binaries before running the suite and
to supply the package audit's required output path. Its archived bytes and
authority/non-authority claims are unchanged.

Registry v3 adds the distinct immutable pack
`matrix_free_payloaded_transfer_block_schwarz_wip_20260720`. It stores the
run-free dual-platform source/evidence archive, exact p010 VXM model, and exact
`0.372 kg` distributed-payload sidecar as three independently SHA-addressed
objects. The included Stage-1 marker records that the one response-blind pilot
was consumed and RED; publication does not authorize a rerun or promote T5.
The earlier v1/v2 tags, manifests, and release assets remain unchanged.

Registry v4 adds
`matrix_free_payloaded_transfer_modal_schwarz_red_wip_20260721`. It preserves
the consumed generation-3 modal-deflated symmetric block-Schwarz experiment,
including its response-blind plan, corrected resource accounting, exact dense
oracle, RED `200 Hz` observation, post-observation relaunch hardening, and
durable exit-78 marker. The new archive is independently SHA-addressed; its
unchanged p010 model and `0.372 kg` payload objects refer back to their exact
v3 release SHAs instead of duplicating bytes. The result rejects this modal
coarse action for promotion and authorizes no rerun or later gate.

Registry v5 adds
`matrix_free_payloaded_transfer_smoothed_aggregation_red_wip_20260721`. It
preserves the complete response-blind Generation-4 p035/p030 fixed-budget
calibration, including the pre-observation v1 invalidation, repaired v2 source
freeze, exact Linux binaries, all 20 files / 180 solves, formal null-selection
RED audit, nested one-shot evidence, and final `198/198` plus `198/198` Linux
verification. The three-translation scalar smoothed-aggregation family is
rejected on both controlling residual and matching persistent memory. No
qualification, p010 scan, target response, or later gate is authorized. The
unchanged p010 model and payload remain SHA references to their v3 assets.

Registry v6 adds
`matrix_free_payloaded_transfer_coarse_polynomial_red_wip_20260721`. It
preserves the complete Generation-6 dual-platform pre-observation freeze,
marker-free p035/p030 anchor preflight, and terminal-RED ten-case p035 P1
screen. All ten markers were consumed once, but all native processes stopped
in response-blind setup before any PCG iteration: six on the production-size
Rademacher unit-norm guard and four distributed six-field cases on a generic
setup gate that emitted no individual failing predicate. No convergence
value, candidate selection, p010 scan, target response, or later gate exists.
The archive is independently SHA-addressed, while the unchanged p010 model and
payload remain exact references to their v3 objects.

Registry v7 adds
`matrix_free_payloaded_transfer_generation7_execution_repair_red_wip_20260721`.
It preserves the separately preregistered repair of Generation 6's
platform-sensitive RHS normalization and incomplete setup-failure telemetry,
plus the exact terminal prefix of the frozen P1A census. Three setup/RHS cases
are GREEN; case four is RED because the distributed `0.372 kg` candidate's
level-0 mass Galerkin audit is `2.32119363768037e-12` versus the immutable
`2e-12` limit. No RHS vector, operator, PCG, p030 topology, p010 scan, forcing,
or response followed the RED record. The new source/evidence archive is
independently SHA-addressed, while the unchanged p010 model and payload remain
references to their exact v3 release objects. Generation 7 is closed and this
transport record authorizes no rerun or later gate.

Registry v8 adds
`matrix_free_payloaded_transfer_generation8_p0_green_wip_20260722`. It
preserves the Generation-8 dual-platform source/binary freeze and the single
marker-free p035/p030 P0 observation. All four complete input hashes and both
native raw headers match; the real Linux preflight used `4,575,232` bytes peak
RSS, zero swaps, and created no markers. P0 stopped before topology, hierarchy,
operator, Krylov, forcing, response, p010, GPU, or Metal work. The new
pointer-free source/evidence archive is independently SHA-addressed, while the
unchanged p010 model and payload remain exact references to their v3 objects.
P0 is immutable and cannot be rerun; publication authorizes only a separately
preregistered P1A preparation, not a P1A launch or any later gate.

Registry v9 adds
`matrix_free_payloaded_transfer_generation8_p1a_green_wip_20260722`. It
preserves the separately preregistered ten-case p035 P1A setup/RHS/resource
census. All ten one-shot cases are GREEN with native return zero, all 30 RHS
audits and all required internal/shadow mass-Gram audits valid, and zero
swaps. The `h1.20` family has materially lower setup storage than the
`h0.70` control. P1A applies no preconditioner/operator and runs no PCG, so it
does not select a degree or condition or promote T5. The archive retains the
exact v8 predecessor pointer required by the frozen P1A lineage, but contains
no v9 self-pointer. Publication permits only a separately preregistered P1B
preparation; p030, p010, response, GPU/Metal, and later gates remain locked.

Registry v10 adds
`matrix_free_payloaded_transfer_generation8_p1b_preparation_green_wip_20260722`.
It preserves the separately audited, non-launching Generation-8 P1B
preparation chain: exact P1A/v9 prerequisites, a self-contained controller
with no native-run surface, the exact ten-case/ninety-solve logical p035
ledger, frozen operation/resource/promotion contracts, and independent GREEN
freeze/ledger audits. No P1B run directory, marker, topology, operator,
preconditioner action, PCG iteration, spectrum, physical forcing, response,
p030, p010, GPU, or Metal observation exists. The archive retains the exact
v9 predecessor pointer required by the P1B lineage but contains no v10 self-
pointer. Publication permits only a separately preregistered P1B execution
plan/controller/source freeze; it does not authorize launching a ledger case
or advancing T5 or any later gate.

Registry v11 adds
`matrix_free_payloaded_transfer_generation8_p1b_terminal_red_wip_20260722`.
It preserves the complete response-blind Generation-8 p035 P1B fixed-action
screen: selected-host preflight, all ten permanent one-shot cases, exact raw
native evidence, an integrity-GREEN terminal prefix, and the independent
terminal no-candidate decision. All candidates pass memory, wall, and swap
gates, but all fail both residual gates; no method promotes and P2 remains
locked. The low-memory `h1.20` family uses about `1.187 GB` persistent /
`1.654 GB` peak at p035, but is 1.53-1.57 times worse than the matching
Generation-2 baseline in the controlling residual. The archive retains the
exact v10 predecessor pointer and excludes its v11 self-pointer. It reuses
the unchanged p010 model and payload as v3 SHA references, but no p010,
forcing, response, GPU, or Metal result was produced. Generation 8 P1B is
closed and publication authorizes no rerun or later gate.

Registry v12 adds
`matrix_free_payloaded_transfer_generation9_global_polynomial_p035_green_wip_20260722`.
It preserves the materially distinct response-blind Generation-9 action that
wraps the complete Generation-2 block-Schwarz preconditioner in fixed degree-2
and degree-3 whole-action Chebyshev inverse polynomials. All four immutable
p035 cases are internally GREEN, swap-free, and below the frozen convergence,
relative-performance, wall, and memory limits; degree 3 ranks first. The exact
terminal decision permits only a new response-blind p030 plan, not p030
execution, p010, forcing/response, GPU/Metal, T5, or product authority. The
archive also preserves the packaging-only Linux failure and its separately
preregistered dual-manifest/platform-dispatch repair. It retains the exact v4
predecessor pointer, excludes its future v5 self-pointer, and reuses the
unchanged p010 model and payload through their v3 SHA objects.

The registry is an identity and transport layer. A stored target is not, by
itself, a numerical pass, product result, or upstream CalculiX bug finding.

## Licensing

Repository-authored scripts and registry documentation are MIT-licensed; see
`LICENSE-CODE`. Pack payloads retain the license or provenance stated in each
manifest. No blanket relicensing of CalculiX, Tenstorrent, model, deck, or
evidence content is implied.
