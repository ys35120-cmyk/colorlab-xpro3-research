# ColorLab · 富士相机的取景与直出色彩

按下快门后马上换一种胶片，上一张照片会保留哪种颜色？我用两台富士相机，分别检查从菜单选片、取景到 JPEG 的每一步。

| 机型 | 最新进展 | 资料 |
| --- | --- | --- |
| **X-Pro3 2.00** | M45 修正 S、M 档的九款胶片选择。电脑回放和 SD 卡回读通过，真机试拍待验证。 | [M45 记录](docs/m45.zh-CN.md) · [安装说明图](docs/m45-guide.png) |
| **X-T3 5.11 / R10** | SD39c 有 FC 实拍比色。机内候选 39c 在电脑上走到全尺寸 JPEG 压缩启动，尚未取得无卡实机成片。 | [X-T3 专页](xt3/README.md) · [色差数据](xt3/sd39c-color.csv) |

## X-Pro3 · 为什么 M 档只能看到 5207

M43 用户反馈，经典 Neg. 后面直接到了 ETERNA，新增选项只剩 5207。我在自己的机身上也复现了这个问题。对方保留手动光圈，把快门拨盘转到 A 后，其他胶片恢复显示。

**M45** 补齐了 S 和 M 两档的选片设置。电脑回放现在会等菜单筛选完成，再验证 P、S、A、M 四档下的 424 帧记录。色表和子屏图案沿用 M43。[查看测试方法和限制](docs/m45.zh-CN.md) · [下载回放数据](data/m45-replay.csv)

<details>
<summary>展开 M45 安装说明图（仅限 X-Pro3 2.00，从 M43 更新）</summary>

![备份 M43、替换文件、组合键开机和试拍步骤](docs/m45-guide.png)

</details>

## X-Pro3 · 九种色彩，保留原厂选择

| M43 / M45 菜单位置 | 扩展效果 |
| --- | --- |
| CLASSIC Neg. 后 | FORTE CHROME（FC） · NOSTALGIC Neg.（NN） · REALA ACE（RA） |
| ETERNA / CINEMA 后 | ETERNA BLEACH BYPASS（EB） |
| 菜单末尾 | Kodak VISION3 250D 5207 · Portra 400 · Ektar 100 · Gold 200 · 富士 FUJICOLOR C200 |

**真机实拍和电脑验证分开记录。** 早期版本分批拍过这九款。R7 试拍时，FC、NN、RA、EB 各存下了一对 RAF 和全尺寸 JPEG。M43 将九款合到同一版，完成了电脑回放和 SD 卡回读，尚未完成九款同版的真机逐项验证。

我也试过 XPan 65:24 宽幅，后来决定把精力留给色彩，已经停止画幅开发。M43 和 M45 都不含 XPan。[M43 阶段记录](docs/m43.zh-CN.md)

## X-Pro3 · 直出和 Lightroom 差多少

我拿每张机内 JPEG 跟同一次曝光的 RAF 比。RAW 在 Lightroom Classic 里套用对应配置，再把两张图对齐，分别看整张照片和具体物体。

![M37 和 M39 的 23 对同帧样本，六款效果的色差中位数与第 95 百分位。详细数字见下方研究记录。](docs/color-comparisons.svg)

最有意思的一组是 Gold 200。三张照片合在一起，色差中位数只有 **1.64**。单看绿叶却到了 **6.11**，机内的叶子更暗、颜色更浓。这也是我会把照片放大看局部的原因。

图里每一行都对应特定的场景和显影配置。数值越小，表示越接近那次 Lightroom 参考。各组拍的内容不同，不能据此给胶片排名。[查看参照配置、局部差异与验证方法](docs/m43.zh-CN.md)

## X-T3 · 如何判断 Forte Chrome 生效了

同一张室内底片，SD39c 直出和 PROVIA 再显影的胶片字段都显示标准。逐像素比较后，直出与自制桌面 FC V2 的平均 ΔE00 为 **1.5215**，与 PROVIA 的平均 ΔE00 为 **5.2161**。这个结果只描述这一张实拍。

机内候选 39c 的独立电脑测试则关注另一件事。选片后，色表什么时候才跟上取景？[查看首次取景、连续换片和 JPEG 的验证结果](xt3/README.md)

[SD28 六色卡与真机比色](xt3/field.md) · [21 项菜单、取景与拍摄](xt3/capture.md) · [原机备份和恢复](xt3/recovery.md)

## 开源资料与交流

**LumaBridge 是独立的闭源项目。** 本仓库的开源许可不涵盖 LumaBridge 的代码、资源和产品。

我把原创研究笔记、脱敏测试记录和离线工具按 [MIT 许可](LICENSE) 公开。可以直接下载和研究，无需关注任何账号。仓库不提供相机固件、SD 启动包、第三方色表或个人原片。

想看实拍对比，欢迎在**小红书、抖音或 B 站**搜索并关注 **玩物有智的爽司**。想领取 X-Pro3 的试拍资料，也可以在其中任一平台联系我，提一句「X-Pro3」就好。

## 复核数据

用 Python 3.10 或更新版本在仓库根目录运行，无需相机或额外依赖。

```sh
python3 tools/verify_replay.py
python3 tools/verify_replay.py --version M45
python3 xt3/verify.py
```

前两条分别核对 [M43 的 230 帧](data/m43-replay.csv) 和 [M45 的 424 帧](data/m45-replay.csv)。第三条检查 X-T3 的 21 项菜单、1,764 组选择组合、8 组首次输出、144 次连续换片、拍摄顺序及色差统计。脚本读取脱敏数据，无法替代相机测试。

[最初的实机笔记](docs/research.zh-CN.md) · [相关开源项目](docs/related-projects.md) · [资源检查工具](tools/inspect_assets.py)

## English

ColorLab studies how film choices carry through to live view and in-camera JPEGs. [X-Pro3 M45](docs/m45.zh-CN.md) restores nine extra looks in shutter-priority and manual modes in desktop replay. SD readback passed. Camera tests are pending. The XPan crop experiment has ended.

The [X-T3 study](xt3/README.md) separates SD39c camera measurements from offline 39c tests. The latter reached the full-size JPEG compression request. A completed standalone camera JPEG remains unverified.

LumaBridge is a separate, closed-source project outside the scope of this license.

Original reports, anonymized observations and offline tools are shared under the MIT License. Camera software, bootable packages, third-party color assets and personal photographs are excluded.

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
