# ePass Next 共用 KiCad 库

用 KiCad 10 打开主板、FR4 侧键板或 NFC 软板的 `.kicad_pro` 文件。三个工程的 `sym-lib-table` 和 `fp-lib-table` 都通过 `${KIPRJMOD}/../pcb_common` 找到 `epass` 库，无需注册全局库。

- 在 `epass.kicad_sym` 维护符号，默认封装使用 `epass:` 前缀。
- 在 `epass.pretty/` 维护封装。部分板上封装做过单独调整，从库更新前请先比较焊盘、阻焊和锡膏层。
- 将项目模型放在 `epass.3dshapes/`，路径以 `${KIPRJMOD}/../pcb_common/epass.3dshapes/` 开头。KiCad 标准模型使用 `${KICAD10_3DMODEL_DIR}`。

主板 U9 使用 `EA3036C_Mainboard`，引脚位置与 `EA3036C` 不同。U12 使用 `HUSB320_BA000`，另存的 `HUSB320_BA000_EasyEDA` 对应不同封装。H3、H4 使用不带电气引脚的 `MountingHole_NoPin`。

## 3D 装配

主板导出 STEP 时启用 `--subst-models --no-dnp`，以便载入与 WRL 同名的 STEP 并排除不装件。默认装配和 `Flip3` 使用 J2，`PanelMate` 使用 J3。两个电池座共享装配空间，导出时应选择实际装配变体。

- J2 和 U11 分别使用 EasyEDA 的 C724121 和 C2874932 模型，模型原点按引脚底面修正。U5 的 `WSON8-8x6.STEP` 以 Y 轴表示高度，在 KiCad 中绕 X 轴旋转 −90°。
- D8、D9 的 DFN1006-3 和 Q6、Q9 的 [SOT883](https://assets.nexperia.com/documents/package-information/SOT883.pdf) 是简化封装模型。一脚标记对应本库焊盘编号，实物方向以器件资料为准。
- NFC 软板上的 TH1 采用[整机装配](../../mech/next-dual-panel.FCStd)中的薄膜及成形引脚包络。J1、J2 共用金手指封装，但背面 PI 补强分别长 3.05 mm 和 3.50 mm，因此模型单独绑定在板上。由库更新封装时保留这两个模型。补强位置按 KiCad 10 的 STEP 导出基准和本板叠层设置，修改叠层后需复核。

## 库文件来源

本库包含项目自制器件、通过 easyeda2kicad 导入的器件，以及来自 KiCad 社区的[符号](https://gitlab.com/kicad/libraries/kicad-symbols)和[封装](https://gitlab.com/kicad/libraries/kicad-footprints)。KiCad 库中归集的器件使用项目库名，部分符号和封装经修改，随附 [KiCad 库许可原文](KiCad-LICENSE.md)。其他第三方资料保留各自的许可。
