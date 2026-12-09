# ColorLab · Fujifilm X-Pro3 2.00 Research

**2026-12-09 milestone:** An X-Pro3 2.00 was reported by the owner to boot from an SD card, display a custom CLASSIC film-box design, and save a full-resolution JPEG with a replacement color table. We inspected the JPEGs and independently matched the reported image hash by reconstructing the two data changes in memory. The current table affects multiple film simulations. Per-slot selection, color accuracy, live-view parity, and an independent hardware reproduction are open.

[中文实机与格式笔记](docs/research.zh-CN.md) · [Hardware observations and data formats](docs/research.md) · [Related GitHub projects](docs/related-projects.md)

## Inspect your own data locally

The CLI requires Python 3.10 or newer and uses the standard library. It reads caller-supplied RGB12 and CLASSIC 4bpp files. It writes only optional grayscale index images and a synthetic identity LUT.

```sh
python3 tools/inspect_assets.py lut input.rgb12
python3 tools/inspect_assets.py bitmap input.4bpp --pgm indices.pgm
python3 tools/inspect_assets.py identity /tmp/xpro3-identity.rgb12
python3 tools/inspect_assets.py lut /tmp/xpro3-identity.rgb12
```

In the grayscale view, pixel brightness stands for a palette index. Actual panel colors require the hardware palette. The identity LUT is a geometry and channel-order control.

## Contributing

If you can share reproducible X-Pro3 2.00 results, a GitHub issue with the exact model and version, SD layout type, boot time, test result, and any sample provenance you can publish would help. For color comparisons, include the stock simulation, exposure, ISO, white balance, and JPEG/RAF relationship. A matched scene with fixed settings is especially helpful. See the [open questions](docs/research.md#open-questions) for details.

This repository contains original notes and offline tools. Fujifilm, Kodak and the named projects are independent of ColorLab. The MIT License applies to the original material in this repository.
