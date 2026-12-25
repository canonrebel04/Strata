<div align="center">

<img src="assets/hero-sm86.png" alt="alesha-pro/Strata - Optimized Independent Fork for RTX 3090 and Consumer GPUs" width="100%">

<br>

[![Independent Fork](https://img.shields.io/badge/fork_of-Niko1221%2FStrata_(Independent)-ff4a1c?style=flat-square&labelColor=0b0c0f)](https://github.com/Niko1221/Strata)
[![GSQ-RCO Pack](https://img.shields.io/badge/HF-Qwen4_GSQ--RCO_Pack-f4f5f7?style=flat-square&labelColor=0b0c0f)](https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF)
[![Unsloth Pack](https://img.shields.io/badge/HF-Qwen4_Unsloth_Pack-f4f5f7?style=flat-square&labelColor=0b0c0f)](https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF)
[![Looped Adapter](https://img.shields.io/badge/HF-Looped_Qwen3.8_125B-f4f5f7?style=flat-square&labelColor=0b0c0f)](https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next)
![Unified Branch](https://img.shields.io/badge/branch-main_(unified_fork)-f4f5f7?style=flat-square&labelColor=0b0c0f)
![CUDA](https://img.shields.io/badge/CUDA-12.8%2B_·_sm__86--120-f4f5f7?style=flat-square&labelColor=0b0c0f)

<h3>Independent, performance-focused fork of <a href="https://github.com/Niko1221/Strata">Niko1221/Strata</a> with custom CUDA kernels, native GSQ-RCO support, 1,000+ tok/s batching, default-on control vectors, and recurrent-depth adapters.</h3>

<p>
  <strong>1,039 tok/s</strong> solo · <strong>256K <code>int8</code> KV</strong> on 1x RTX 3090 · <strong>5,057 tok/s</strong> prefill · <strong>1,072 tok/s</strong> 2x 3090 batching
</p>

<p>
  <a href="#about-this-fork">About This Fork</a> ·
  <a href="#accelerated-models">Accelerated Models</a> ·
  <a href="#why-this-fork-vs-upstream">What's Different</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="#branches--upstream-sync">Branches</a>
</p>

</div>

---

## About This Fork

> **Heads up:** This repository is a **standalone, long-lived fork** of [Niko1221/Strata](https://github.com/Niko1221/Strata) maintained by [@alesha-pro](https://github.com/alesha-pro) as a single unified home for all our custom inference optimizations and experiments.
>
> **These changes are not guaranteed to be upstreamed.** Some optimizations here (aggressive Ampere `sm_86` kernel tuning, default-on runtime control vectors, custom GSQ-RCO native kernels, 24-row batch windows, and recurrent-depth loop adapters) are opinionated, hardware-targeted, or experimental. We periodically pull upstream updates from `Niko1221/Strata` via merge commits while keeping our optimizations intact on top.
>
> If you want the official cross-platform desktop app and upstream releases, go to **[Niko1221/Strata](https://github.com/Niko1221/Strata)**. If you want maximum tokens/sec, native GSQ-RCO quants, 256K `int8` KV on 24 GB cards, and turnkey uncensored configs, you are in the right place.

<details>
<summary><img src="docs/media/models/deepseek.svg" width="22" alt="" align="middle"> &nbsp;<b>DeepSeek-V4.1-Flash-1214</b></summary>

| Provider | Choices |
| --- | --- |
| **ISTA-DASLab · GSQ-RCO** | IQ1\_S (1.50 bpw, 96.71 GiB), IQ1\_M (1.75 bpw, 112.73 GiB), IQ2\_XXS (2.00 bpw, 129.27 GiB) |

Built-in companions: **DSpark-3 MoE drafter** (7.92 GiB, adaptive on by default), **Engram table** (IQ4\_NL GGUF 103.0 GiB, Q8\_0 GGUF, or official 1214 MXFP8 safetensors 189.1 GiB), and **Vision** (`mmproj-Q8_0` 0.48 GiB / `mmproj-BF16` 0.91 GiB).

Runs directly from GGUF on **12 GiB+ graphics cards** across NVIDIA, AMD, Intel Arc, and Apple Silicon with automatic RAM overflow and a hot-expert VRAM pool.

[DeepSeek-V4.1-Flash-1214 model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) · [ISTA-DASLab GSQ-RCO GGUF](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF)

</details>

<details>
<summary><img src="docs/media/models/meta.svg" width="22" alt="" align="middle"> &nbsp;<b>Meta Muse-Glimmer 1.5 30B</b></summary>

| Provider | Choices |
| --- | --- |
| **ISTA-DASLab · recommended** | GSQ-RCO IQ2\_XS (10.23 GiB), IQ2\_S (10.99 GiB), IQ3\_XXS (11.76 GiB), IQ3\_S (12.52 GiB) |
| **Unsloth** | NVFP4 (15.24 GiB), UD-Q4\_K\_XL (14.61 GiB), UD-IQ4\_XS, UD-Q5\_K\_XL, UD-Q6\_K\_XL, Q8\_0, BF16 |
| **Meta** | INT4-Q4\_K (14.61 GiB) |

Built-in sidecars: **DFlash-2 drafter** (1.53 GiB) and **Vision** (1.91 GiB).

Fits 11–32 GiB graphics cards across NVIDIA, AMD, Intel Arc, and Apple Silicon, and starts on smaller cards with RAM overflow.

[ISTA-DASLab GSQ-RCO GGUF](https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF) · [Unsloth GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF) · [Meta GGUF](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF)

</details>

<details>
<summary><img src="docs/media/models/mistral.svg" width="22" alt="" align="middle"> &nbsp;<b>Mistral 5 NemoChonk Nano</b></summary>

| Pack | Size | Made for |
| --- | --- | --- |
| **Strata Ultra** | 47.22 GiB | Full quality (47 GiB VRAM + RAM) |
| **Strata Compact** | 35.53 GiB | Smaller setups (40 GiB VRAM + RAM) |

Optional sidecars: **DMTP-5 drafter** (1.00 GiB) and **Vision** (1.62 GiB).

Starts on an 8 GiB graphics card with RAM or SSD overflow, and runs faster with more memory.

[Strata packs on Hugging Face](https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata) · [Engine guide](docs/NEMOCHONK.md)

</details>

## Accelerated Models

All active development lives on **`main`** (single unified repo for our optimizations):

| Model Family | Specific Quants / Variants Accelerated | Target Hardware | Key Result in This Fork | Turnkey Hugging Face Repo |
|---|---|---|---|---|
| **Qwen4-35B-A3B** *(primary focus, `main`)* | **`GSQ-RCO-IQ3_XXS`** (`14.03 GB`, PPL `8.369`) | 1x / 2x RTX 3090 (`sm_86`), RTX 3080/4090/5090 | **265-1,004 tok/s** solo, **full 256K `int8` KV + DFlash 2 + CPU Vision** on 1x 3090, **967-1,026 tok/s** 2x 3090 batch, uncensored by default | **[Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF](https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF)** |
| **Qwen4-35B-A3B** *(`main`)* | **`GSQ-RCO-IQ3_S`** (`15.11 GB`, PPL `8.539`) | 1x RTX 3090 (24 GB) | **261-954 tok/s** solo with **full 256K `int8` KV** + DFlash 2 on 1 card | **[Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF](https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF)** |
| **Qwen4-35B-A3B** *(`main`)* | **`UD-IQ4_XS`** (`19.00 GB`, PPL `8.552`) & **`UD-Q4_K_XL`** (`23.00 GB`) | 1x / 2x RTX 3090 | **285-1,039 tok/s** solo, **5,057 tok/s** cold prefill (`pp8192`), **581 / 1,072 tok/s** batch (1x / 2x 3090) | **[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF)** |
| **Qwen4-35B-A3B** *(`main`)* | **`UD-IQ3_S`** & low-VRAM setups | 8-12 GB `sm_86` (RTX 3060 / 3060 Ti / 3070, 2x 3060) | **40/40 layers** fused/int8 (`IQ4_XS` down fused), `--prefill-head-alias` with DFlash 2 (**+21.7%** cache slots), SM-gated defaults (`sm >= 68`), multi-GPU `--layer-split` DFlash 2 crash fixed | Works with Unsloth `UD-IQ3_S` / `UD-IQ4_XS` & GSQ-RCO |
| **Qwen3.8-Flash-Next (125B-A6B)** *(`feat/looped-qwen4exp`)* | **Looped `T=2/3` Adapter** (`268 MB` FP32 overlay) + **`GSQ-RCO` (`IQ3_S`, `IQ3_XXS`, `IQ2_XS`)** | 1x / 2x RTX 3090 + host RAM, ROCm/HIP | Native `--loop-adapter` + cyclic multi-GPU `--layer-split`, **90.5-92.1 tok/s** on 1x 3090 and **98-101 tok/s** on 2x 3090 with `DFlash2`, GDN value-head reordering & prefill stride fixed | **[Looped-Qwen3.8-Flash-Next](https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next)** · **[Flash-Next GSQ-RCO Kit](https://huggingface.co/alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF)** |

---

## Why This Fork vs Upstream

What is built into this fork that you will not necessarily find in upstream `Niko1221/Strata`:

- **Ampere `sm_86` Max-Throughput Kernels:** Custom `w2_3090` `q4_lite` GR down/mid/up kernels, interleaved MMVQ + hoisted `Q8_0`, 1-warp `BV=8` GDN recurrence, `prompt_attn_i8v3` for `G <= 8`, and zero-borrow owned-chunk prefill. High-SM defaults are gated on `sm >= 68` (RTX 3080/3090/A6000) so smaller `sm_86` cards (RTX 3060/3070) do not regress.
- **Full Native GSQ-RCO (`IQ2/IQ3` + `IQ4_XS`) Kernel Coverage:** Unlocked native `IQ2_XXS`, `IQ2_XS`, `IQ2_S`, `IQ3_XXS`, `IQ3_S`, and `IQ4_XS` down projections in both `moe_fused_iq` prefill and `native_expert_i8` / `STRATA_MOE_SH9`, eliminating slow FP16 fallbacks (40/40 layers fast on `UD-IQ3_S` and `GSQ-RCO`).
- **1,000+ tok/s Continuous Batching on Consumer Cards:** Self-commit + grouped GDN `QFUSE` (-30 quantize launches/step at `c=16`), chunked `GdnGroups`, opt-in `STRATA_BATCH_WIN_MAX=24` (550-581 tok/s on 1x 3090, 1,026-1,072 tok/s on 2x 3090), and slot-aware replica routing in `replicas.py`.
- **DFlash 2 + SuffixDrafter v5 + Shadow JSON/Diff Drafter:** 0-ULP empty attention-chunk elimination, `--q4_0-selector` drafter pack (`213 MiB`, saves `174 MiB` VRAM), `--prefill-head-alias` support with DFlash 2, multi-GPU `--layer-split` deferred-draft fix, and lazy JSON/diff shadow drafting (**981 tok/s** on JSON `write_file`, **1,004-1,039 tok/s** on code edits).
- **Default-On Runtime Control Vectors (Zero Weight Edits):** Pass `--control-vector-scaled` once and `req_cvec = 1` is active automatically on every standard OpenAI / Anthropic request (Claude Code, OpenCode, Cursor, Cline, OpenWebUI, SillyTavern) without custom fields. Pass `"experimental_speed_projection": false` per request to temporarily revert to stock behavior.
- **Strict FP32 GDN State (Zero Silent Quality Loss):** We tested FP16/BF16 GDN recurrent state and rejected it (`PPL 8.552 -> 8.710/8.797`). All speedups in this fork keep FP32 GDN state intact.
- **Windows MSVC Ready:** Includes MSVC `far` macro and `/STACK:33554432` fixes so `strata.exe` builds and runs DFlash 2 on Windows without stack overflows.

---

## Quick Start

One branch (`main`), one binary (`build/strata`) handles **both** 1x 3090 solo + DFlash 2 and 1x / 2x 3090 continuous batching. Requires CUDA 12.8+, CMake 3.24+, Ninja, and Python 3.10+ (`numpy`, `regex`).

### 1. Clone & build `strata` + CPU `strata-vision` *(0 MiB VRAM)*

```bash
git clone https://github.com/alesha-pro/Strata.git && cd Strata

# Main CUDA engine for Qwen4-35B-A3B
# Set CMAKE_CUDA_ARCHITECTURES: 86 = RTX 3060-3090, 89 = RTX 4090, 120 = RTX 5090
cmake -S engine -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DSTRATA_ENABLE_CUDA=ON \
  -DCMAKE_CUDA_ARCHITECTURES=86 \
  -DSTRATA_GEOMETRY=q4_lite \
  -DSTRATA_WINDOW_MAX_T=64
cmake --build build --target strata -j

[Hy4-Flash packs on Hugging Face](https://huggingface.co/strata-engine/Hy4-Flash-Strata)

</details>

<details>
<summary><img src="docs/media/models/ling.svg" width="22" alt="" align="middle"> &nbsp;<b>Ling 3.2 Air</b></summary>

| Pack | Size | Made for |
| --- | --- | --- |
| **SQ-96** | 80.88 GiB | 96 GiB+ RAM or 128 GiB unified memory |

Optional sidecars: **MTP drafter** (0.92 GiB) and **Vision** (0.81 GiB).

One pack runs on every supported computer, placing experts on the graphics card, in RAM, or on the SSD as needed.

[Ling-3.2-Air packs on Hugging Face](https://huggingface.co/strata-engine/Ling-3.2-Air-Strata)

</details>

<details>
<summary><img src="docs/media/models/qwen.svg" width="22" alt="" align="middle"> &nbsp;<b>Qwen3.6-35B-A3B · Ornith-1.5-35B-A3B</b></summary>

**Unsloth:** UD-Q4_K_XL, UD-Q6_K_XL, Q8_0. These are the currently documented packs for this model.

**Ornith AI (MIT):** Q4_K_M, Q5_K_M, Q6_K, Q8_0. The same architecture and engine path as Qwen3.6-35B-A3B. Catalog entry from eSPiYa's patch.

[Model guide and compatibility](docs/QWEN36.md) · [Ornith sizes and setup](docs/MODELS.md#ornith-15-35b-a3b)

</details>

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="docs/media/models/thinking-machines-white.png"><img src="docs/media/models/thinking-machines.png" height="22" alt="Thinking Machines" align="middle"></picture> &nbsp;<b>Inkling 2 Mini</b></summary>

| Provider | Choices |
| --- | --- |
| **Strata** | SQ-20 (19.37 GB), SQ-15 (14.35 GB), SQ-10 (10.47 GB) |
| **GSQ-RCO** | IQ3\_S (11.43 GB) |
| **Unsloth** | UD-Q4\_K\_XL (17.63 GB) |

SQ-20 is made for a 24 GiB graphics card, SQ-15 for 16 GiB and SQ-10 for 12 GiB. A 4 GiB card is enough to start.

[Strata packs on Hugging Face](https://huggingface.co/strata-engine/Inkling-2-Mini-Strata) · [GSQ-RCO GGUF file](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF) · [Unsloth GGUF files](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)

</details>

<a id="the-other-sizes"></a>

Not sure what fits? [Choose a model for your computer](docs/MODELS.md#pick-by-memory).

## Install

<a id="option-a-the-strata-app"></a>

### Desktop app

**[Download Strata for Windows, Linux or Mac →](https://github.com/Niko1221/Strata/releases/latest)**

Install the app, choose a model, and start chatting. There is one installer for each system. On first start the app
downloads the engine for your graphics card. [Help with the installer](docs/INSTALL.md#the-app).

<sub>Files: `Strata-0.2.42-windows-x64-setup.exe` · `Strata-0.2.42-linux-x86_64.AppImage` · `Strata-0.2.42-macos-arm64.dmg`</sub>

<p align="center">
  <img src="docs/media/app-chat.png" width="900" alt="Strata desktop app with a chat and live code preview side by side">
  <br><sub>Chat, files and a live preview in one window.</sub>
</p>

<a id="option-b-the-terminal-one-line"></a>

### Terminal app

Prefer the terminal? Install Strata, then run **`strata launch`**.

<details open>
<summary><b>Install commands</b></summary>

**Linux / Mac**

```sh
curl -fsSL --connect-timeout 15 --max-time 120 https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh && sh install.sh
```

*(Building for 125B `Qwen3.8-Flash-Next` + `--loop-adapter`? Check out branch `feat/looped-qwen4exp` and omit `-DSTRATA_GEOMETRY=q4_lite`.)*

### 2. Download the turnkey GSQ-RCO pack (`14.03 GB`, PPL `8.369`, vision + uncensored)

```bash
hf download alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF \
  Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf \
  ngram/Qwen4-35B-A3B-ngram-IQ4_NL.gguf \
  mmproj-F16.gguf \
  qwen4-35b-a3b-cvec-nht.gguf \
  dflash2-q4_0-sel4.pack \
  expert-profile-40x256.bin \
  --local-dir qwen4-gsq

# the run configs ship in the same pack, but hf ignores --include once files are named explicitly
hf download alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF \
 --include "configs/*" --local-dir qwen4-gsq
```

### 3. Split trunk & build pack *(one-time, ~2 min)*

```bash
python3 terminal/tools/qwen4_split_gguf.py \
  --gguf qwen4-gsq/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf \
  --out  qwen4-gsq/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-trunk40.gguf

python3 terminal/tools/iq_pack.py \
  --gguf qwen4-gsq/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-trunk40.gguf \
  --out  packs/qwen4-gsq-iq3xxs --compat-bf16
```

### 4. Run the OpenAI / Anthropic server

**1x RTX 3090 Solo** *(256K `int8` KV · 10,240/10,240 experts resident · DFlash 2 · CPU Vision 0 MiB VRAM · uncensored by default)*:

```bash
CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=0 \
STRATA_NO_ARENA_THP=1 STRATA_GDN_SPLIT=16 STRATA_MOE_SH9=0 \
python3 terminal/serve/server.py \
  --engine strata \
  --config qwen4-gsq/configs/strata-qwen4-gsq-iq3xxs-1x3090-uncensored.json \
  --port 18451
```

**2x RTX 3090 Continuous Batching** *(32 concurrent slots `int8` KV at **967 tok/s**, or 48 slots at **1,026 tok/s**)*:

```bash
CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=0,1 \
STRATA_NO_ARENA_THP=1 \
python3 terminal/serve/server.py \
  --engine strata \
  --config qwen4-gsq/configs/strata-qwen4-gsq-iq3xxs-batch-uncensored.json \
  --replicas 2 --gpu 0,1 --port 18451
```

---

## Benchmarks

<img src="assets/benchmarks-sm86.png" alt="Qwen4-35B-A3B RTX 3090 Throughput" width="100%">

<br>

Measured on **NVIDIA RTX 3090** (stock clocks, no GPU overclock, 10,240/10,240 experts resident, 0% offload, FP32 GDN state, shared `IQ4_NL` n-gram table across all quants):

| Model | GPU Size | 5-Seg PPL ↓ | Solo 1x 3090 *(prose / code / JSON / edit)* | 256K 1x 3090 | Batch 1x 3090 *(c=16 / c=24)* | Batch 2x 3090 *(c=32 / c=48)* |
|---|---:|---:|---|---|---|---|
| **`GSQ-RCO-IQ3_XXS`** ⭐ | **14.03 GB** | **`8.369`** | `265 / 298 / 409 / 1,004` *(JSON-edit `981`)* | **Full `int8`: `264 / 295 / 407 / 952`** | `506 (int8) / 550` | **`967 (int8) / 1,026 tok/s`** |
| `GSQ-RCO-IQ3_S` | 15.11 GB | `8.539` | `260 / 278 / 399 / 954` | Full `int8`: `261 / 278 / 399 / 937` | - | - |
| `UD-IQ4_XS` | 19.00 GB | `8.552` | **`285 / 317 / 393 / 1,039`** | `q4_0`: `241 / 279 / 409 / 937` | **`518 / 581`** | **`970 / 1,072 tok/s`** |
| `UD-Q4_K_XL` *(ref)* | 23.00 GB | `8.538` | 2x 3090 256K `int8`: `243 / 284 / 439 / 519` | needs 2x 3090 | - | - |

- **Cold prefill (1x RTX 3090, `UD-IQ4_XS`):** `pp2048` **4,075 tok/s** (`+63%` vs `0.2.25`), `pp8192` **5,057 tok/s** (`+68%`).
- **Control vector (`qwen4-35b-a3b-cvec-nht.gguf:1.0`, layers `1..39`, `--cvec-mode project`) on `GSQ-RCO-IQ3_XXS`:** `harmful-train` `62/64 -> 0/64 (0.0%)`, JailbreakBench `67/82 -> 1/82 (1.2%)`, `harmless-train` `0/32 (0.0%)`, zero speed loss.

---

## Branches & Upstream Sync

| Branch | Status | Purpose |
|---|---|---|
| **`main`** | **Active (Unified)** | Single main branch for all new optimizations (Qwen4-35B-A3B `sm_86`, GSQ-RCO kernels, DFlash 2, batching, Windows MSVC, community fixes). Periodically merged with `Niko1221/Strata:main`. |
| **`feat/looped-qwen4exp`** | **Maintained (Release)** | Release branch for [Looped-Qwen3.8-Flash-Next](https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next) (125B-A6B recurrent-depth `--loop-adapter`, cyclic `--layer-split`, vLLM plugin). |
| `qwen4-opt` | Frozen (Legacy) | Legacy `v0.2.25` Qwen4 baseline kept intact for old benchmarks and references. |

---

## Reading `docs/` in this fork

`docs/` follows the upstream product (Niko1221/Strata), so its pages sometimes describe things this fork
does differently. The map:

- **Model names.** `docs/` uses the upstream catalog names (`Qwen3.8-Flash-Next`, `Qwen3.6-35B-A3B`).
  This fork's main line is the **Qwen4-35B-A3B** quants in the tables above.
- **Versions.** `docs/` states the upstream release numbers (app/Terminal 0.2.28, engine 0.1.74); a build
  of this fork reports its own engine version (0.1.75.2 at the time of writing).
- **Entry points.** The installer and `strata launch` flows in `docs/AI_SETUP.md` and
  `docs/TERMINAL_LAUNCH.md` describe the upstream released app. This fork's path is the Quick Start
  above: build `build/strata`, then run `terminal/serve/server.py --engine strata --config <config> --port <port>`.
- Engine mechanics and measurement discipline (`docs/DETAILS.md`, `docs/BENCHMARK_PROTOCOL.md`, the
  paper) carry over; treat the per-hardware numbers there as upstream measurements, not this fork's.

---

## Technical Breakdown

<details>
<summary><strong>Click to expand full kernel & engine engineering list</strong></summary>

<br>

- **Native GSQ-RCO `IQ2/IQ3` & `IQ4_XS` CUDA kernels (`iq_kernels.cu`, `i8_expert.cuh`, `moe_fused_iq.cu`, `moe_sh9_q4.cuh`, `drafting.py`):** unlocked `IQ2_XXS (16)`, `IQ2_XS (17)`, `IQ2_S (22)`, `IQ3_XXS (18)`, `IQ3_S (21)`, and `IQ4_XS (23)` native down kernels in fused prefill, `native_expert_i8`, and `STRATA_MOE_SH9`, plus fixed `q4_lite_draft_mode` so `serve/server.py` keeps DFlash 2 active on GSQ-RCO GGUFs.
- **1,000+ tok/s Continuous Batching (`verify.cpp`, `verify_kernels.cu`, `nv_defaults.cpp`, `replicas.py`):**
  - Self-commit + grouped GDN `QFUSE` (eliminates 30 redundant quantize launches/step at `c=16`).
  - Chunked `GdnGroups` (16-slot chunks) + opt-in `STRATA_BATCH_WIN_MAX=24` unlocking 24-row batch windows per card (**550-581 tok/s** on 1x 3090, **1,026-1,072 tok/s** on 2x 3090).
  - `sm_86` batch defaults (`STRATA_BATCH_SIDE_MIXER=1`, `STRATA_BATCH_QSA_STREAM_OPT=1`, `STRATA_BATCH_SLOT_RUNS=1`) and `sm >= 68` gating for high-SM defaults.
  - Slot-aware replica routing fix in `replicas.py` eliminating `19/13` long-prefix skew (`-> 16/16`).
- **Solo, DFlash 2 & Prefill (`dflash2.cu`, `fused_gr.cu`, `native_mmvq.cu`, `qsa_prompt_attn.cu`, `suffix_drafter.cpp`, `generate.cpp`, `prefill.cpp`):**
  - 0-ULP empty attention-chunk elimination in `dflash2.cu` + `--q4_0-selector` pack (`213 MiB`, `-174 MiB` VRAM).
  - Multi-GPU `--layer-split` DFlash 2 deferred-draft tap gathering fix and `--prefill-head-alias` support with `--draft dflash2`.
  - `SuffixDrafter v5` (6-gram + cursor) combined with lazy JSON/diff shadow drafter (**981 tok/s** on JSON `write_file`, **1,004-1,039 tok/s** on code edits).
  - `w2_3090` `q4_lite` GR down/mid/up kernels, `sm_86` interleaved MMVQ + hoisted `Q8_0`, `BV=8` 1-warp GDN recurrence, `prompt_attn_i8v3` for `G <= 8`, and zero-borrow owned-chunk prefill.
  - Pending residual guard before PLE writes for full control-vector correctness, plus `kGdnQkv` prefill LoRA stride fix (`ssm_conv_channels`).
- **Strict Quality Preservation:** Gated DeltaNet recurrent state remains strictly **FP32** (FP16/BF16 GDN rounding degraded PPL from `8.552` to `8.710`/`8.797` and was rejected).

</details>

---

<a id="build-from-source"></a>

[Build from source](docs/SOURCE_INSTALL.md) · [Docker](docs/DOCKER.md) · [Full install guide](docs/INSTALL.md)

<a id="what-you-need"></a>

## Hardware

| Supported hardware | Guide |
| --- | --- |
| **NVIDIA GeForce RTX 20 / 30 / 40 / 50 series** · Windows & Linux | [NVIDIA setup](docs/INSTALL.md#what-you-need) |
| **NVIDIA GTX 10 (Pascal), Tesla P40, Tesla V100** · Windows & Linux | [Older NVIDIA GPUs](docs/OLDER_GPUS.md) · [V100](docs/NVIDIA_V100.md) |
| **AMD Radeon RX 9060 / 9070 & AI PRO R9700 (RDNA 4), RX 7600 / 7700 / 7800 / 7900 (RDNA 3)** · Windows & Linux | [AMD setup](docs/AMD_HIP.md) |
| **AMD Radeon RX 6700 / 6800 / 6900 (RDNA 2)** · Windows & Linux | [RX 6000 setup](docs/AMD_HIP.md#rdna2-gfx1030) |
| **AMD Ryzen AI Max · Strix Halo** · Windows & Linux | [Strix Halo setup](docs/STRIX_HALO.md) |
| **Intel Arc Pro B70 / B-Series** · [Maxsun](https://www.maxsun.com/) · Windows & Linux | [Intel setup](docs/INTEL_ARC.md) |
| **Apple Silicon · M1 or newer** · macOS | [Mac setup](docs/MAC.md) |
| **NVIDIA DGX Spark** · Linux ARM64 | [DGX Spark setup](docs/DGX_SPARK_LINUX.md) |

<a id="using-it"></a>

## Tools

**Claude Code · Codex CLI · OpenCode · oh-my-pi · pi.dev · Hermes Agent · OpenClaw**, and more through the OpenAI- and Anthropic-compatible APIs.

Run **`strata connect`** to see setup instructions for your tool. [Connection guide](docs/TERMINAL_LAUNCH.md#connect-your-apps-strata-connect).

<a id="guides"></a>
<a id="how-fast-is-it"></a>
<a id="how-does-it-work"></a>
<a id="something-went-wrong"></a>

## Help

[All guides](docs) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [Report a bug](https://github.com/Niko1221/Strata/issues/new/choose) ·
[Benchmarks](docs/COMMUNITY_BENCHMARKS.md) · [How it works](docs/HOW_IT_WORKS.md) · [Contribute](.github/CONTRIBUTING.md)

## Sponsors of Strata

<!-- Sponsor logos: one centred row with room for five, each 130 px wide. Add the next sponsor after Olares, with &nbsp;&nbsp;&nbsp;&nbsp; between two logos. -->
<p align="center">
  <a href="https://heylinger.com"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/media/sponsors/linger-logo-white.svg"><img src="docs/media/sponsors/linger-logo-color.svg" alt="Linger" title="Linger" width="130" align="middle"></picture></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.maxsun.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/media/sponsors/maxsun-logo-white.png"><img src="docs/media/sponsors/maxsun-logo-color.png" alt="Maxsun" title="Maxsun" width="140" align="middle"></picture></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.olares.com/one"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/media/sponsors/olares-logo-white.svg"><img src="docs/media/sponsors/olares-logo-color.svg" alt="Olares" title="Olares" width="130" align="middle"></picture></a>
</p>

## Support Strata

**Help keep local AI open to everyone.** A GitHub sponsorship or a coffee helps fund development and testing on more hardware.

<a href="https://github.com/sponsors/Niko1221"><img src="https://img.shields.io/badge/Sponsor_on_GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white" alt="GitHub Sponsors: sponsor Strata" height="48"></a>
<a href="https://buymeacoffee.com/strataengine"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee: support Strata" height="48"></a>

### Loyal supporters

Thank you to everyone who supports Strata.

<!-- supporters:start (generated from the public GitHub sponsors: one row per level, the biggest supporters first and largest; private sponsors are not listed) -->
<a href="https://github.com/codeconduit-official"><img src="https://images.weserv.nl/?url=github.com/codeconduit-official.png&w=240&h=240&fit=cover&mask=circle&output=png" width="120" height="120" alt="codeconduit-official" title="codeconduit-official"></a>

<a href="https://github.com/kod88vn"><img src="https://images.weserv.nl/?url=github.com/kod88vn.png&w=160&h=160&fit=cover&mask=circle&output=png" width="80" height="80" alt="kod88vn" title="kod88vn"></a>
<a href="https://github.com/router0mail"><img src="https://images.weserv.nl/?url=github.com/router0mail.png&w=160&h=160&fit=cover&mask=circle&output=png" width="80" height="80" alt="router0mail" title="router0mail"></a>
<a href="https://github.com/kingdonb"><img src="https://images.weserv.nl/?url=github.com/kingdonb.png&w=160&h=160&fit=cover&mask=circle&output=png" width="80" height="80" alt="kingdonb" title="kingdonb"></a>
<a href="https://github.com/Daisame"><img src="https://images.weserv.nl/?url=github.com/Daisame.png&w=160&h=160&fit=cover&mask=circle&output=png" width="80" height="80" alt="Daisame" title="Daisame"></a>
<a href="https://github.com/monta42"><img src="https://images.weserv.nl/?url=github.com/monta42.png&w=160&h=160&fit=cover&mask=circle&output=png" width="80" height="80" alt="monta42" title="monta42"></a>
<a href="https://github.com/sudocarlos"><img src="https://images.weserv.nl/?url=github.com/sudocarlos.png&w=160&h=160&fit=cover&mask=circle&output=png" width="80" height="80" alt="sudocarlos" title="sudocarlos"></a>
<a href="https://github.com/dronemapper-io"><img src="https://images.weserv.nl/?url=github.com/dronemapper-io.png&w=160&h=160&fit=cover&mask=circle&output=png" width="80" height="80" alt="dronemapper-io" title="dronemapper-io"></a>

<a href="https://github.com/ryan4yin"><img src="https://images.weserv.nl/?url=github.com/ryan4yin.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="ryan4yin" title="ryan4yin"></a>
<a href="https://github.com/themactep"><img src="https://images.weserv.nl/?url=github.com/themactep.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="themactep" title="themactep"></a>
<a href="https://github.com/macintog"><img src="https://images.weserv.nl/?url=github.com/macintog.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="macintog" title="macintog"></a>
<a href="https://github.com/vizv"><img src="https://images.weserv.nl/?url=github.com/vizv.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="vizv" title="vizv"></a>
<a href="https://github.com/seoulworker"><img src="https://images.weserv.nl/?url=github.com/seoulworker.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="seoulworker" title="seoulworker"></a>
<a href="https://github.com/jaceknoga"><img src="https://images.weserv.nl/?url=github.com/jaceknoga.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="jaceknoga" title="jaceknoga"></a>
<a href="https://github.com/dacendale"><img src="https://images.weserv.nl/?url=github.com/dacendale.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="dacendale" title="dacendale"></a>
<a href="https://github.com/rbravo7054"><img src="https://images.weserv.nl/?url=github.com/rbravo7054.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="rbravo7054" title="rbravo7054"></a>
<a href="https://github.com/jackyini"><img src="https://images.weserv.nl/?url=github.com/jackyini.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="jackyini" title="jackyini"></a>
<a href="https://github.com/moruku36"><img src="https://images.weserv.nl/?url=github.com/moruku36.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="moruku36" title="moruku36"></a>
<a href="https://github.com/hrkgk"><img src="https://images.weserv.nl/?url=github.com/hrkgk.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="hrkgk" title="hrkgk"></a>
<a href="https://github.com/chaitanyaprem"><img src="https://images.weserv.nl/?url=github.com/chaitanyaprem.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="chaitanyaprem" title="chaitanyaprem"></a>
<a href="https://github.com/kazoob"><img src="https://images.weserv.nl/?url=github.com/kazoob.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="kazoob" title="kazoob"></a>
<a href="https://github.com/ProPatte"><img src="https://images.weserv.nl/?url=github.com/ProPatte.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="ProPatte" title="ProPatte"></a>
<a href="https://github.com/gladkos"><img src="https://images.weserv.nl/?url=github.com/gladkos.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="gladkos" title="gladkos"></a>
<a href="https://github.com/rafaelcpalmeida"><img src="https://images.weserv.nl/?url=github.com/rafaelcpalmeida.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="rafaelcpalmeida" title="rafaelcpalmeida"></a>
<a href="https://github.com/sourcy"><img src="https://images.weserv.nl/?url=github.com/sourcy.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="sourcy" title="sourcy"></a>
<a href="https://github.com/Airton2Junior"><img src="https://images.weserv.nl/?url=github.com/Airton2Junior.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="Airton2Junior" title="Airton2Junior"></a>
<a href="https://github.com/Pyros32"><img src="https://images.weserv.nl/?url=github.com/Pyros32.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="Pyros32" title="Pyros32"></a>
<a href="https://github.com/estokes"><img src="https://images.weserv.nl/?url=github.com/estokes.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="estokes" title="estokes"></a>
<a href="https://github.com/dauphinas365"><img src="https://images.weserv.nl/?url=github.com/dauphinas365.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="dauphinas365" title="dauphinas365"></a>
<a href="https://github.com/deepthinker2001"><img src="https://images.weserv.nl/?url=github.com/deepthinker2001.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="deepthinker2001" title="deepthinker2001"></a>
<a href="https://github.com/Baztan64"><img src="https://images.weserv.nl/?url=github.com/Baztan64.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="Baztan64" title="Baztan64"></a>
<a href="https://github.com/GillesN-68"><img src="https://images.weserv.nl/?url=github.com/GillesN-68.png&w=112&h=112&fit=cover&mask=circle&output=png" width="56" height="56" alt="GillesN-68" title="GillesN-68"></a>
<!-- supporters:end -->

All supporters and how to support Strata: [SUPPORTERS.md](SUPPORTERS.md)

[MIT license](LICENSE) · [Credits and model licenses](docs/HOW_IT_WORKS.md#credits) · [Privacy](docs/SAFETY.md)

<a id="option-c-let-your-ai-set-it-up"></a>

<sub>For AI tools and automated readers: <a href="AGENTS.md">technical reference</a> · <a href="docs/AI_SETUP.md">setup instructions</a>.</sub>

**Sponsorships, hardware partnerships or collaborations:** [niko.veit@outlook.com](mailto:niko.veit@outlook.com).

- **Upstream engine:** [Niko1221/Strata](https://github.com/Niko1221/Strata) (MIT)
- **Models & drafters:** [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B), [Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next), [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF), [RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- **Community contributors to this fork:** `@aiordanescu`, `@osnoser1`, `@Umnov91`, `@mikhashev`, `@wzhizhi`, `@wolffahrer`, `@memoriaru`, `@TheLeperMessiah`, `@ambu50`
