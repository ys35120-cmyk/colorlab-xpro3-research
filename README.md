# ColorLab

**富士相机的取景与直出色彩研究 · Fujifilm color research from viewfinder to JPEG**

用 FORTE CHROME 拍一张，马上切到 NOSTALGIC Neg.（NN）。取景变了，正在生成的上一张 JPEG 还能保留按快门时的颜色吗？

If I shoot in FORTE CHROME and immediately switch to NOSTALGIC Neg., does the viewfinder change while the first JPEG keeps the look I chose at the shutter?

<p>
  <a href="#x-pro3"><img width="49%" src="docs/x-pro3.png" alt="X-Pro3 · 九款扩展胶片模拟 / Nine additional film simulations"></a>
  <a href="#x-t3"><img width="49%" src="docs/x-t3.png" alt="X-T3 · FORTE CHROME 实拍比色 / Forte Chrome camera tests"></a>
</p>

**中文**　[X-Pro3](#x-pro3) · [X-T3](#x-t3) · [复核数据](#verification) · [开源与交流](#project)<br>
**English**　[X-Pro3](#nine-film-simulations) · [X-T3](#forte-chrome) · [Run the checks](#verification) · [License & contact](#project)

## X-Pro3

**机身版本 2.00 · SD 卡实验 / Firmware 2.00 · SD card experiments**

### 九款扩展胶片模拟

M43 把九款效果放进同一张卡，保留原厂选择。M45 沿用这套色表和 CLASSIC 子屏胶卷图，修正了快门优先和手动曝光模式下的菜单问题。

| 菜单位置 / Menu position | 扩展效果 / Additional looks |
| --- | --- |
| CLASSIC Neg. 之后 / After CLASSIC Neg. | FORTE CHROME (FC) · NOSTALGIC Neg. (NN) · REALA ACE (RA) |
| ETERNA / CINEMA 之后 / After ETERNA | ETERNA BLEACH BYPASS (EB) |
| 列表末尾 / End of menu | Kodak VISION3 250D 5207 · Portra 400 · Ektar 100 · Gold 200 · FUJICOLOR C200 |

**同一张照片里，色差有多大？** 我用 M37 和 M39 拍了六款效果，拿 23 张机内 JPEG 与同次曝光的 RAF 在 Lightroom Classic 里的显影结果逐一比较。一张 Gold 200 照片里，浅色窗帘的中位色差 ΔE00 只有 **0.65**，绿叶却达到 **6.11**。机内直出的叶子更暗，颜色也更浓。

**按下快门后，照片会串色吗？** R7 试拍时，FC、NN、RA、EB 各存下了一张 RAF 和一张 6240 × 4160 JPEG。四张 JPEG 的胶片字段都写着 PROVIA，但按图像分块比色，每张都最接近拍摄时选的效果。取景、子屏和机械快门动作也都正常。

**为什么只剩 5207？** 在 M43 上，S、M 档可能只显示 5207 这一款新增效果。电脑回放显示，即使选中它，传给拍摄流程的仍是 PROVIA。M45 补齐了这两个档位的选片设置。P、S、A、M 四档共 **424 帧电脑回放**通过，SD 卡也已回读核对。早期版本分批实拍过九款，M45 仍需在同一台机身上逐款核对取景、快门和成片。

[实拍与 M43 记录](docs/m43.zh-CN.md) · [M45 菜单修正](docs/m45.zh-CN.md) · [M43 → M45 安装图，仅限 X-Pro3 2.00](docs/m45-guide.png) · [早期实机笔记](docs/research.zh-CN.md)

### Nine film simulations

On the **X-Pro3 (firmware 2.00)**, M43 brings the [nine looks listed above](#x-pro3) to one SD card alongside the factory options. M45 keeps the same color tables and CLASSIC submonitor artwork.

**Where did the colors differ?** I compared 23 in-camera JPEGs from M37 and M39 with Lightroom Classic renders of the same exposures across six looks. In one Gold 200 frame, the median color difference (ΔE00) was **0.65 for the curtains** and **6.11 for the leaves**. The camera rendered the foliage darker and more saturated.

**Which look reached the JPEG?** With R7, I captured one RAF and one 6240 × 4160 JPEG for each of FC, NN, RA and EB. All four JPEGs reported PROVIA in their metadata. Comparing small regions of each image against five references showed that each JPEG came closest to the look selected at capture. Live view, the submonitor and the mechanical shutter worked in these four tests.

**Why did only 5207 appear?** In shutter priority and manual mode, M43 could hide the other eight additions and pass PROVIA to the capture process. M45 corrected the menu settings for both modes. **424 desktop replay frames** across P, S, A and M passed, and the SD card files matched the tested build. Earlier camera tests covered the nine looks across several builds. A full camera test of all nine on M45 remains open.

[Early camera tests](docs/research.md) · [M45 notes (中文)](docs/m45.zh-CN.md) · [M43 replay CSV](data/m43-replay.csv) · [M45 replay CSV](data/m45-replay.csv)

<details>
<summary><strong>展开六款实拍比色图 / View the six-look comparison</strong></summary>

![机内 JPEG 对比 Lightroom，圆点为中位数，竖线为第 95 百分位 / In-camera JPEG vs. Lightroom. Dots show median ΔE00 and vertical marks show the 95th percentile.](docs/color-comparisons.svg)

圆点表示中位数，竖线表示第 95 百分位。数值越小，越接近所选 Lightroom 参照。各组场景和配置不同，不能用来给胶片排名。

Dots show the median and vertical marks show the 95th percentile. Lower ΔE00 means a closer match to the chosen Lightroom rendering. Scenes and profiles vary, so the rows cannot rank the simulations.

[比色数据 / Color data](data/color-comparisons.csv) · [显影配置与方法 / Profiles and method (中文)](docs/m43.zh-CN.md)

</details>

> XPan 65:24 画幅实验已停止，M43 和 M45 都不含此功能。<br>
> Work on the XPan 65:24 crop has ended. Neither M43 nor M45 includes it.

## X-T3

**机身版本 5.11 · 基于 R10 / Firmware 5.11 · Based on R10**

### FORTE CHROME 实拍与取景

在 X-T3 上，我把 FORTE CHROME 作为第 21 个选项加入菜单，分别检查直出色彩和换片后的第一帧取景。

**SD39c 真机实拍。** 我保留一张室内 FC 直出，再用同一张 RAF 在相机上按 PROVIA 重新显影，最后把自制桌面 FC V2 色表套在这张 PROVIA 上。三张图的胶片字段都显示标准，逐像素比较却能看出差异。

| SD39c 直出对照 / Reference for the SD39c JPEG | 平均 / Mean ΔE00 | 中位数 / Median | P95 |
| --- | ---: | ---: | ---: |
| 自制桌面参照 / Desktop FC V2 | **1.5215** | 1.3394 | 3.3420 |
| 机内再显影 / In-camera PROVIA | **5.2161** | 5.3163 | 8.6103 |

这张照片的直出更接近桌面 FC V2。样本只有一个室内场景，未与富士原生 FC 直接对比。

**39c 机内候选版，仅电脑回放。** 21 项菜单选择都能保存并读回，8 组首次输出均已启用 FC 色表。144 次连续切换中，24 次设置通知在刷新之后才到，第二次提交时颜色才跟上。全尺寸 JPEG 测试到达压缩启动，尚未取得这版无卡运行的真机成片。

[研究总览](xt3/README.md) · [SD14 至 SD39c 实拍](xt3/field.md) · [菜单、取景与拍摄](xt3/capture.md) · [原机备份与恢复](xt3/recovery.md)

### Forte Chrome

On the **X-T3 (firmware 5.11)**, I added Forte Chrome as the 21st menu option on R10. I tested the color of a captured JPEG and the timing of preview updates separately.

**SD39c camera test.** I kept the original Forte Chrome JPEG, processed the same RAF in the camera using PROVIA, then applied my desktop FC V2 color table to that PROVIA image. All three files reported the standard film setting. Across the full image, the JPEG was closer to **desktop FC V2 (mean ΔE00 1.5215)** than to **PROVIA (5.2161)**. This single indoor exposure tells us how the JPEG compares with my reference. I did not test it against Fujifilm’s native Forte Chrome.

**Standalone candidate 39c, desktop replay only.** All 21 choices survived a simulated save and reload. The FC table was active at the first output in all eight cases. In 24 of 144 switches, the settings notification arrived after the refresh and the preview caught up on the second submission. Replay reached the start of full-size JPEG compression. A completed in-camera JPEG from a card-free boot remains unverified.

[Color measurements](xt3/sd39c-color.csv) · [First output](xt3/first-view.csv) · [Preview switches](xt3/lcd-switches.csv) · [All X-T3 datasets](xt3/data) · [Research notes (中文)](xt3/README.md)

> X-Pro3 的安装说明和卡文件不适用于 X-T3。<br>
> The X-Pro3 installation guide and SD card files do not apply to the X-T3.

## Verification

**复核数据 / Run the checks**

在仓库根目录使用 Python 3.10 或更新版本运行，无需相机或第三方依赖。脚本检查公开记录的一致性，不会运行固件或重新显影原片。

Run these commands from the repository root with Python 3.10 or later. They check the published records using the standard library. They do not run camera firmware or render RAW files.

```sh
python3 tools/verify_replay.py
python3 tools/verify_replay.py --version M45
python3 xt3/verify.py
```

| 核对工具 / Tool | 核对内容 / Coverage |
| --- | --- |
| [X-Pro3](tools/verify_replay.py) | M43 230 帧、M45 424 帧，选片、取景和 JPEG 各阶段 / 230 M43 frames and 424 M45 frames across selection, preview and JPEG processing |
| [X-T3](xt3/verify.py) | 1,764 组菜单组合、8 组首次输出、144 次换片、拍摄顺序及色差 / 1,764 menu combinations, 8 first outputs, 144 switches, capture order and color statistics |

<details>
<summary>色表与子屏资源检查 / Inspect color tables and submonitor graphics</summary>

[检查工具 / Asset inspector](tools/inspect_assets.py)

前两条命令读取你提供的 RGB12 色表和 CLASSIC 4bpp 图案。灰度值表示调色板索引，实际颜色取决于硬件调色板。后两条生成并检查一份恒等色表，用来核对排列和通道顺序。

Supply your own RGB12 table and CLASSIC 4bpp bitmap for the first two commands. Grayscale values represent palette indices. Actual display colors depend on the hardware palette. The last two commands generate and inspect an identity table to check layout and channel order.

```sh
python3 tools/inspect_assets.py lut input.rgb12
python3 tools/inspect_assets.py bitmap input.4bpp --pgm indices.pgm
python3 tools/inspect_assets.py identity /tmp/xpro3-identity.rgb12
python3 tools/inspect_assets.py lut /tmp/xpro3-identity.rgb12
```

</details>

## Project

**开源与交流 / License & contact**

[Stewart Young · 玩物有智的爽司](https://github.com/ys35120-cmyk)　·　[MIT License](LICENSE)　·　[相关项目 / Related work](docs/related-projects.md)

原创研究笔记、脱敏测试记录和离线工具可按 MIT 许可使用，无需关注即可下载。仓库不提供相机固件、SD 启动包、第三方色表或个人原片。**LumaBridge 是独立的闭源项目**，其代码、资源和产品均不在本许可范围内。

Original notes, anonymized test data and offline tools are available under the MIT License. No follow is required. The repository excludes camera firmware, bootable SD packages, third-party color tables and personal photos. **LumaBridge is a separate, closed-source project** outside this license.

想看实拍对比，欢迎在小红书、抖音或 B 站搜索 **玩物有智的爽司**。想了解 X-Pro3 试拍资料，可以在这些平台联系我，注明「X-Pro3」。

For photo comparisons, find **玩物有智的爽司** on Xiaohongshu, Douyin or Bilibili. To ask about the X-Pro3 test materials, mention “X-Pro3” in your message.

ColorLab 是独立研究项目，与富士、柯达无隶属关系。<br>
ColorLab is an independent project with no affiliation to Fujifilm or Kodak.
