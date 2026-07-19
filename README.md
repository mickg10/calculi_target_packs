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
then independently checks byte count and SHA-256. It never executes pack
content. Use `--extract` only for deterministic `.tar.zst` pack archives.

## Adding a pack

1. Stage only the minimal reproducible inputs, scripts, and small evidence.
   Exclude build trees, live outputs, credentials, caches, and replaceable
   duplicate files.
2. Build deterministic archives with `scripts/build_archive.py`.
3. Name each release asset `sha256-<full digest>.<extension>`.
4. Write and validate `packs/<pack-id>/manifest.json`.
5. Run `scripts/rebuild_index.py`, `scripts/verify_registry.py`, and a clean
   download verification before publishing the pack reference elsewhere.

The registry is an identity and transport layer. A stored target is not, by
itself, a numerical pass, product result, or upstream CalculiX bug finding.

## Licensing

Repository-authored scripts and registry documentation are MIT-licensed; see
`LICENSE-CODE`. Pack payloads retain the license or provenance stated in each
manifest. No blanket relicensing of CalculiX, Tenstorrent, model, deck, or
evidence content is implied.
