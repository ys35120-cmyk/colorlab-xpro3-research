# ColorLab · 富士 X-Pro3 的九种直出色彩

**X-Pro3 2.00 · SD 卡实验 · M43 收尾**

我最想解决的是拍照时的一件小事。取景时喜欢的颜色，按下快门后能不能留在那张 JPEG 里？哪怕我拍完马上换了另一款胶片，上一张也应该保留拍摄时的选择。

从最初几款胶片共用一张色表，到 M43 把九种扩展效果放在同一张 SD 卡上，这次研究就到这里。整个过程保留了机身原有固件。

我也做过一版 **XPan 65:24** 宽幅实验。后来想了想，我拿起 X-Pro3，最在意的还是色彩。我已经把卡切回 M43，决定停下画幅开发。**M43 不含 XPan，ColorLab 这一阶段的开发也到此结束。**

[研究记录](docs/m43.zh-CN.md) · [实拍比色数据](data/color-comparisons.csv) · [电脑回放记录](data/m43-replay.csv) · [English](#english)

## 九种色彩，保留原厂选择

| M43 菜单位置 | 扩展效果 |
| --- | --- |
| CLASSIC Neg. 后 | FORTE CHROME（FC） · NOSTALGIC Neg.（NN） · REALA ACE（RA） |
| ETERNA / CINEMA 后 | ETERNA BLEACH BYPASS（EB） |
| 菜单末尾 | Kodak VISION3 250D 5207 · Portra 400 · Ektar 100 · Gold 200 · 富士 FUJICOLOR C200 |

**真机实拍和电脑验证分开记录。** 早期版本分批拍过这九款。R7 试拍时，FC、NN、RA、EB 各存下了一对 RAF 和全尺寸 JPEG。M43 将九款合到同一版，完成了电脑回放和 SD 卡回读，尚未完成九款同版的真机逐项验证。

## 直出和 Lightroom 差多少

我拿每张机内 JPEG 跟同一次曝光的 RAF 比。RAW 在 Lightroom Classic 里套用对应配置，再把两张图对齐，分别看整张照片和具体物体。

![M37 和 M39 的 23 对同帧样本，六款效果的色差中位数与第 95 百分位。详细数字见下方研究记录。](docs/color-comparisons.svg)

最有意思的一组是 Gold 200。三张照片合在一起，色差中位数只有 **1.64**。单看绿叶却到了 **6.11**，机内的叶子更暗、颜色更浓。这也是我会把照片放大看局部的原因。

图里每一行都对应特定的场景和显影配置。数值越小，表示越接近那次 Lightroom 参考。各组拍的内容不同，不能据此给胶片排名。[查看参照配置、局部差异与验证方法](docs/m43.zh-CN.md)

## 开源资料与交流

我把原创研究笔记、脱敏测试记录和离线工具按 [MIT 许可](LICENSE) 公开。可以直接下载和研究，无需关注任何账号。仓库不提供相机固件、SD 启动包、第三方色表或个人原片。

想看实拍对比，欢迎在**小红书、抖音或 B 站**搜索并关注 **玩物有智的爽司**。想领取 X-Pro3 的试拍资料，也可以在其中任一平台联系我，提一句「X-Pro3」就好。

## 复核数据

用 Python 3.10 或更新版本在仓库根目录运行，无需相机或额外依赖。

```sh
python3 tools/verify_replay.py
```

脚本会检查 200 组拍摄前后选择和 30 帧排队记录。试着在 CSV 副本里把一次拍摄的最后一列改成另一款胶片，再把副本路径传给脚本，就能看到它指出哪一帧用了错误的色表。

[最初的实机笔记](docs/research.zh-CN.md) · [相关开源项目](docs/related-projects.md) · [资源检查工具](tools/inspect_assets.py)

## English

ColorLab is an independent color study for the Fujifilm X-Pro3 running firmware 2.00. M43 brings nine additional looks together on one SD card. Earlier builds were tested on the camera in separate groups. The combined M43 build passed desktop replay and SD readback. A complete nine-look camera test on M43 remains unverified.

I ended development with M43 and set aside the experimental XPan crop to keep the project focused on color. This repository shares the original notes, anonymized observations and offline tools under the MIT License. Camera software, bootable packages, third-party color assets and personal photographs are excluded.

[Early hardware observations](docs/research.md) · [Project references](docs/related-projects.md)

The asset inspector requires Python 3.10 or newer and uses the standard library. It reads caller-supplied RGB12 and CLASSIC 4bpp files. It writes only optional grayscale index images and a synthetic identity LUT.

```sh
python3 tools/inspect_assets.py lut input.rgb12
python3 tools/inspect_assets.py bitmap input.4bpp --pgm indices.pgm
python3 tools/inspect_assets.py identity /tmp/xpro3-identity.rgb12
python3 tools/inspect_assets.py lut /tmp/xpro3-identity.rgb12
```

In the grayscale view, pixel brightness stands for a palette index. Actual panel colors require the hardware palette. The identity LUT is a geometry and channel-order control.

ColorLab is an independent project. Fujifilm and Kodak have no affiliation with it.
