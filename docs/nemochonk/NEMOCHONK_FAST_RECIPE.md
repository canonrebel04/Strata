# NemoChonk-Nano-95B-A7B fast recipe (RTX 3060 12 GB / 32 GB RAM)

Fastest measured launch on this box where host RAM (not VRAM) is the dominant
limiter: the pack streams from the NVMe SSD and only a fraction of experts stay
resident in RAM. Settings:

| Setting | Value | Why |
| :--- | :--- | :--- |
| Context | `8192` | Smallest useful context; leaves RAM for expert residency |
| KV format | `q4_0` | Half the KV memory of int8; supported by the pack engine (`ncx --kv q4_0`) |
| Vision | off | Saves ~1.6 GiB RAM / VRAM of picture encoder |
| MTP / DMTP5 | off | The 1 GiB drafter is not resident on a 12 GB card and adds RAM pressure; DMTP5 measured slower here |
| `NCX_RAM_KEEP_GIB` | `1` | Keep 1 GiB host RAM free so the OS does not reclaim the resident expert cache |

## Launch

Launcher (normal serve path, config at `terminal/strata-nemochonk-compact.json`):

```sh
/home/cachy/Local-LLM/Strata/terminal/run-nemochonk-compact.sh
```

Equivalent `strata launch` invocation (uses the saved preset
`nemochonk-compact-fast`):

```sh
strata launch --preset nemochonk-compact-fast
```

Explicit form:

```sh
strata launch --family nemochonk \
  --model-path /run/media/cachy/ChinaNumbaOne/Strata-data/models/nemochonk/NemoChonk-Nano-95B-A7B-Compact.strata \
  --context 8192 --vision off --mtp off \
  --set kv=q4_0 --set NCX_RAM_KEEP_GIB=1
```

`--set KEY=VALUE` is the supported pass-through for engine flags that
`strata launch` does not model explicitly (e.g. `--set cpu-experts=24`,
`--set spec=2` map to `ncx --cpu-experts 24 --spec 2`). The preset store lives
at `~/.config/strata/launch-presets/nemochonk-compact-fast.json`; `kv` is passed
via `--set kv=q4_0` because pack launches do not write the `--kv` field into the
run config by default.

## Notes

- Do not re-enable `--dmtp5` on the 12 GB card; it costs RAM and was slower in
  measurement.
- Free host RAM before launch for better throughput; RAM capacity is the
  bottleneck, not VRAM.
- Model files live on the ChinaNumbaOne NVMe (`/run/media/cachy/ChinaNumbaOne/...`).
