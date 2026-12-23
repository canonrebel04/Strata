# TurboQuant KV cache plan (Strata core engine)

Status: design only. Strata's existing `q4_0` KV already applies Walsh-Hadamard
rotation and is the current default; this plan adds a real TurboQuant codec
beneath the existing attention loop instead of duplicating q4_0 paths.

## Architecture

Add a KV codec with `block_bytes`, `encode`, and `decode_rotated` hooks and share
query preparation/output inverse-rotation with `q4_0`; only the codec differs.
TurboQuant uses seeded signs + normalized Hadamard, per-vector norm, and a
fixed Gaussian scalar codebook. Start with 4-bit MSE mode: rotate Q once, keep
decoded K/V rotated, inverse-rotate the attention output once.

## Implementation order

1. CPU reference + golden vectors.
2. CUDA encode/decode parity.
3. CUDA decode-to-scratch attention, then fused optimization.
4. Fit math + `--kv turbo4` CLI, experimental CUDA-only.
5. HIP, then SYCL, then Metal, each passing the same gates before enabling.

## Compatibility / fit math

Block size = `norm_bytes + ceil(d*bits/8)` + alignment. Total KV = tokens x
layers x KV_heads x 2 x block_size (+ scratch/padding). Example: d=128 with an
f32 norm is 68 bytes vs F16's 256. Append `turbo4` to the KV enum without
renumbering; snapshots store format version, bits, dimension, seed, rotation and
codebook IDs plus layout and reject/recompute on mismatch. Explicit requests on
unsupported hardware/dimensions fail; only `auto` may fall back to F16 with a
logged reason.

## Test strategy

Rotation round-trip, packing, zero/outlier vectors, non-finite handling;
cross-backend decoded-value tolerance; attention/logit error vs F16 benchmarked
against q4_0; chunked vs full prefill, masks, cache copy/shift, snapshot
round-trip; Python/C++ byte-count parity; assert selected format/kernel so a
fallback cannot pass as success.

## Top failure modes

Wrong rotation/seed/normalization (including double inversion), snapshot/layout
mismatch across backends, and accidental fallback masking missing support.
