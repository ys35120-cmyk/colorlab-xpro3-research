# Hardware observations and data formats

> Historical snapshot from December 9, 2026. See the [final project summary](../README.md#english) for M43 and the [replay data](../data/m43-replay.csv) for the later per-frame tests.

## Hardware evidence

| Test | Result | Evidence |
| --- | --- | --- |
| Single-purpose SD entry diagnostic | Rear green LED stayed on with the main LCD dark. Ordinary boot worked after removing the card and reinstalling the battery. | Owner report and two privately retained photos. |
| Ordinary three-file startup with stock color data | Green LED stayed on. Main LCD and buttons did not respond. Mac readback matched all three source files. No JPEG or RAF was added. | Owner report and post-test hashes. |
| Initial two-file comparison | Dark main LCD, no status light, no menu or shutter response. Ordinary boot worked after removing the card. | Owner report. |
| Late LED diagnostic | No light was observed on that attempt. The image passed its file CRC and both files matched their SHA-256 values on the Mac. Neither the ROM read result nor actual LED behavior at the late checkpoint could be isolated on camera. | Owner report and post-test hashes. |
| Later two-file recovery-layout boot, stock-color control | Reported to start and save DSCF5935.JPG. Full-size 6240 × 4160 JPEG, X-Pro3 2.00, captured at 12:33:34 local time. | Card-boot attribution from the operator. EXIF checked locally. |
| Later two-file recovery-layout boot, shared Kodak 5207 table | Reported to start and save DSCF5936.JPG. Full-size 6240 × 4160 JPEG, X-Pro3 2.00, captured at 12:53:07 local time. Operator also observed a custom CLASSIC design under PRO Neg. Std. | Operator report, EXIF, and exact data reconstruction. The JPEG was reported under PRO Neg. Hi. |
| Faster read variant | The operator still reported more than one minute of startup. | The actual read path and any fallback are unverified. |

The later operator report put regular two-file startup at about 1–2 minutes on the same body. The earlier and later sightings differ. A longer wait is one possible factor, and timing alone does not establish the cause. At present the successful observation comes from one body. The card layout and two files identify the specific test family. They do not attest to internal storage write activity.

JPEG SHA-256, for comparison with copies of the same privately held files:

| File | SHA-256 |
| --- | --- |
| DSCF5935.JPG | `69ec19f32cead84848cfdda2993aa9575c8f9995643b81022bec2861bfbae425` |
| DSCF5936.JPG | `fbd7b1eb8949bc44bc0da121dd1e19b64d6807897bbd006b9a1ed8f00e735d7b` |

Both images use f/1.4, ISO 640 and −0.33 EV in EXIF. The respective shutter times are 1/32000 s and approximately 1/950 s, a difference of about 5 EV in shutter exposure. The images establish saved JPEGs and do not support a quantitative color match, relative rendering-stage order, or a claimed RAW-to-JPEG equivalence. The matching RAFs were unavailable.

## Data layout

The offsets below refer to the X-Pro3 2.00 **recovery-layout RAM image**, a 66,535,424-byte intermediate image reconstructed from the official input by FujiMod. Its baseline SHA-256 prefix is `4806038ec4f72736`. The ordinary startup image is a separate baseline.

- **RGB12 cube.** Offset `0x163A448`, length 32,768 bytes. There are 16³ nodes. Each contains little-endian `u16` components R, G, B, and a fourth word. In the stock identity table the fourth word is zero. The stored index is `r + 16*g + 256*b`, where R varies fastest. The identity value is `axis_index * 0x111`. This identifies the storage format. The rendering-domain encoding and interpolation remain open.
- **CLASSIC asset.** A 176×176 image uses 4 bits per pixel, 88 bytes per row and 15,488 bytes total. The left pixel is stored in the high nibble. The first changed tile starts at `0x150CE50`. In the checked bitmap directory at `0x14569A4`, zero-based record `0x12C` is entry 300 and refers to that address. The next record `0x12D` starts at `0x1510AD0`. Keep zero-based record indices distinct from one-based identifiers when comparing findings.
- **Byte scope.** The exact reported custom RAM image was reconstructed locally in memory from the recorded recovery baseline and the two data assets. The table replacement changed 22,500 bytes and the CLASSIC asset changed 4,069 bytes. The resulting SHA-256 was `79511d0a4e25b22c1855ba7d64f3624faa05c88e894af4c381d337324a1fdbb3`. The locally checked reconstruction had no executable code change in that RAM image.

## Verifying local copies

Use the README's offline tool to inspect the data you already have. The test color table has SHA-256 `4392c537865721c1a25ab633526c21a097120e5fb49dd00715c321c32209d3ca` and first node `[128, 8, 100, 0]`. The test CLASSIC tile has SHA-256 `2f931a557dded66abb90f31730384b33d07d2efe98162b088f3b18e7a853f055`. The synthetic identity generator is usable without any project-specific input. Synthetic tests checked all 4,096 nodes, nibble orientation in the grayscale output, and invalid-size rejection. We also ran the inspector against both retained input assets and checked their hashes.

## Open questions in the first round

1. Find which rendering stage consumes the shared cube and whether the system can select a table for one film simulation. The observed global color change supports shared application. The observation does not resolve whether it is before or after the stock film transform.
2. Check the LUT domain, stored-to-runtime channel order, and interpolation separately. A matched stock/custom pair with exposure, white balance, and scene fixed can determine whether the scene-level error is explained by encoding, axis order, or the transform stage. Record the on-camera simulation separately from the CLASSIC label.
3. Verify JPEG output and live view on a reserved test slot while checking that other stock simulations retain their appearance. Independent naming and shortening startup are later milestones.
