# row236 TT-GMG fine target v1

The exact reduced row236 GMG dump used by the TT-GMG/CUDA/CPU target work.
The release stores the existing Zstandard stream byte-for-byte. Its compressed
and decompressed identities are both pinned in `manifest.json`.

This pack makes the target transport reproducible. It does not turn the
current 2/8 TT-GMG gate score into a full solver pass.
