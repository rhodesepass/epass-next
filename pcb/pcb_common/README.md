# ePass Next 共用 KiCad 库

用 KiCad 10 打开主板、FR4 侧键板或 NFC 软板的 `.kicad_pro` 文件。三个工程的 `sym-lib-table` 和 `fp-lib-table` 都通过 `${KIPRJMOD}/../pcb_common` 找到 `epass` 库，无需注册全局库。

- 在 `epass.kicad_sym` 维护符号，默认封装使用 `epass:` 前缀。
- 在 `epass.pretty/` 维护封装。部分板上封装做过单独调整，从库更新前请先比较焊盘、阻焊和锡膏层。
- 将项目模型放在 `epass.3dshapes/`，路径以 `${KIPRJMOD}/../pcb_common/epass.3dshapes/` 开头。KiCad 标准模型使用 `${KICAD10_3DMODEL_DIR}`。

主板 U9 使用 `EA3036C_Mainboard`，引脚位置与 `EA3036C` 不同。U12 使用 `HUSB320_BA000`，另存的 `HUSB320_BA000_EasyEDA` 对应不同封装。H3、H4 使用不带电气引脚的 `MountingHole_NoPin`。

## 库文件来源

本库包含项目自制器件、通过 easyeda2kicad 导入的器件，以及来自 KiCad 社区的[符号](https://gitlab.com/kicad/libraries/kicad-symbols)和[封装](https://gitlab.com/kicad/libraries/kicad-footprints)。KiCad 库中归集的器件使用项目库名，部分符号和封装经修改，随附 [KiCad 库许可原文](KiCad-LICENSE.md)。其他第三方资料保留各自的许可。
