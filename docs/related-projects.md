# Related GitHub projects

> This reference list covers the initial investigation. See the [project summary](../README.md#english) and the [X-T3 research archive](../xt3/README.md) for later results.

Checked 2026-12-09, China Standard Time. GitHub search covered X-Pro3 and XPro3 variants, 5207, LUT, still JPEG, firmware, recent issues and pull requests, and the active FujiMod branch. The combination of per-slot user LUT and original still JPEG remains unverified on X-Pro3 2.00 in the public upstream material we reviewed.

| Lead | Scope and relevance |
| --- | --- |
| [FujiMod X-Pro3 discovery profile, PR #1037](https://github.com/justjake/fujimod/pull/1037) | Merged Dec 2 in China Standard Time. Moves bmpietras's X-Pro3 discovery profile into board and firmware records. This is continuing emulator work. |
| [FujiMod X-Pro3 2.00 shooting field notes, issue #1052](https://github.com/justjake/fujimod/issues/1052) | dustyFski reports X-Pro3 2.00 and X100V 3.01 tests from RAM-only SD boot and internal storage. The observations cover still image dimensions, aspect ratios, metadata, and playback behavior. The test topic is distinct from color table selection. |
| [FujiMod recovery field observations, issue #809](https://github.com/justjake/fujimod/issues/809) | Another relevant X-Pro3 2.00 operator record from dustyFski. Useful for interpreting lamp and live-view observations, which the report shows can vary with the boot path. |
| [FujiMod model status at f2a9b3c](https://github.com/justjake/fujimod/blob/f2a9b3cb9fe55aed4e21f176360e5e9667dcfb40/catalog/progress/xpro3/2.00/progress.generated.json) | At this Dec 9 revision, the X-Pro3 2.00 project walkthroughs for card films, film simulations and film editor remain `not-run`. This describes the project matrix. |
| [nicoleroux35/xpro3-200](https://github.com/nicoleroux35/xpro3-200/tree/7299d9a7f458854719f0b5198cb2b55cc7ef3ad5) | X-Pro3 2.00 reverse-engineering and emulator research. The latest checked main revision is Nov 27. |
| [johnborillo/xt3-cfw](https://github.com/johnborillo/xt3-cfw/tree/1ac513674cdf533cf106d89f865aaf309bf04c20) and [PR #7](https://github.com/johnborillo/xt3-cfw/pull/7) | The base project reports custom still JPEG and live-view film rows on X-T3 5.11. The open Nov 29 PR named KODAK 5207 targets X-T3 and documents offline acceptance using a separately sourced LUT. |
| [ILFforever/fujifilm-ptp-recipes](https://github.com/ILFforever/fujifilm-ptp-recipes) | Documents reading and writing camera recipe slots C1–C7 over USB. A separate source for stock simulation and recipe metadata. |

A search for current LUT results also found [kubot64/filmsim PR #29](https://github.com/kubot64/filmsim/pull/29), which compares desktop RAF conversion using CIRAWFilter, and [PCIEARIA/A6400-Extra-Menu issue #21](https://github.com/PCIEARIA/A6400-Extra-Menu/issues/21), which discusses X-Pro3 styling as a feature idea for a Sony project.


## X-T3 follow-up

[Original question](https://github.com/Yiliiiiiiii/fujifilm-xt3-r6-firmware/issues/4) · [Upstream observations](https://github.com/Yiliiiiiiii/fujifilm-xt3-r6-firmware/issues/4#issuecomment-7536769136) · [ColorLab follow-up](https://github.com/Yiliiiiiiii/fujifilm-xt3-r6-firmware/issues/4#issuecomment-7764618937)

The [recovery notes](../xt3/recovery.md) separate the upstream camera tests from our local simulations. External work remains under its own terms.
