# ePass Next · 明日方舟电子通行证 Next

ePass Next(电子通行证 Next) 是一款以手机游戏《明日方舟》的周边「通行认证」系列为灵感的电子挂牌，延续了初代电子通行证项目。它用 720 × 1280 的竖屏播放干员动画，侧边有独立电源键和六电极触摸滑条，可用滑动和轻触操作菜单。设备端还可运行电子书、视频播放器等应用。[初代硬件](https://github.com/rhodesepass/hardware)

本仓库维护 ePass Next 的硬件设计源文件，包括主板、FR4 侧键板、NFC 软板、共用 KiCad 库及 FreeCAD 整机装配。

## 硬件工程

- **主板 R1.0** 采用全志 D1s、ESP32-C3、BQ25792 和 NU1680，L2 用于 Wi-Fi 和 BLE。[KiCad 主板工程](pcb/mainboard/pcb.kicad_pro)
- **FR4 侧键板** 采用 CH584F，集成六电极触摸滑条、独立机械电源键及 NFC 匹配电路。[KiCad 侧键板工程](pcb/fr4_side_keys/fr4_side_keys.kicad_pro)
- **NFC 软板** 采用双层错位四匝，J1 接侧板，J2 接主板。桥接段的 TH1 焊盘用于搭焊薄膜 NTC。[KiCad 软板工程](pcb/nfc_y_fpc/nfc_y_fpc.kicad_pro)
- **整机与外壳** 用 FreeCAD 打开 [C 框整机装配](mech/next-dual-panel.FCStd)。当前 Flip3 电池包络为 44.5 × 62.1 × 4.70 mm，整张磨砂 PET 面贴组默认隐藏，方便检查内部走线。

三块板使用 KiCad 10，共用 [`pcb/pcb_common`](pcb/pcb_common) 下的 `epass` 符号库和封装库。复制单个工程时，保留同级的 `pcb_common` 目录。自定义 3D 模型随库提供，标准模型从 KiCad 10 的 3D 模型库加载。

### 背板与线圈

铝框厚 8 mm。平塑料背板采用 0.60 mm 等厚片材，外形 49.2 × 95 mm。线圈和引线共用一个贯穿窗，薄膜 TH1 与 C146 共用另一个贯穿窗。按以下名义叠层选用边框胶和 NFC 固定胶，胶厚指装配后厚度。装配前核对电池最大外形、膨胀预留、胶层压缩量和膜头位置。

| 电池厚度包络 | 边框胶 | NFC 固定胶 | 含整张面贴的总厚度 |
|---|---:|---:|---:|
| 4.7 mm 与 4.6 mm 同一背板位置 | 0.05 mm | 0.10 mm | 8.41 mm |
| 5.0 mm 备用位置，须另核 TH1 引脚成形 | 0.45 mm | 0.50 mm | 8.81 mm |

磨砂 PET 面贴无内孔，沿背板外沿内收 0.35 mm，外接尺寸 48.5 × 94.3 mm。按 0.20 mm 绝缘磨砂基材、无底印和 0.06 mm 胶设计。若改为 0.10 mm 底印和 0.13 mm 胶，整机增厚 0.17 mm。避免金属化膜、导电油墨和导电胶。面贴不承受电池压紧力。

Qi 接收总成外径 35 mm，含隔磁片厚 0.60 mm，出线长 18 mm。隔磁片朝电池，两条绝缘引线沿线圈窗上方的共用槽引至 L14。先试装，再按焊点剪线。

### R1.0a 共用物料与首件检查

- 主板 Qi 谐振电容 C146 采用 68 nF、50 V，C147 和 C148 各用 56 nF、100 V。三颗均为 1206 C0G，并联总值 180 nF。选用最大厚度 0.95 mm 的器件，替换时核对厚度、交流电流和装配间隙。首件复测谐振和满载温升。[Qi 原理图](pcb/mainboard/qi.kicad_sch)
- 侧板 NFC 接收分压 R5 与主板 R15 共用 5.1 kΩ，R7 与主板 R87、R90 共用 3 kΩ，均为 0402、±1%。这是首件试装值。装入隔磁片和铝框后，核对 NFC_CTR 状态，测量无卡和有卡时的 NFCI 波形及读距，再批量装配。[侧板原理图](pcb/fr4_side_keys/fr4_side_keys.kicad_sch)
- 主板 RN5、RN6 保持四路独立 100 kΩ、±1% 排阻。RN5 参与使能时序，RN6 参与电源反馈，不得与其余 10 kΩ 排阻混装。[电源原理图](pcb/mainboard/pm_indep.kicad_sch)

### TH1 薄膜测温

软板 J2.13 接主板 FPC2.1（BAT_TS），J2.12 接 FPC2.2（回路地）。旧主板 FPC2.1 接地，装配前须核对主板版本。TH1 与主板 J1、J3.1 共用 U13.16 的 TS 输入，只能接一个测温元件。

- 按 [THINKING TTF 25 mm 规格图](https://www.thinking.com.tw/upload/productdesigntools2/files/en-NTC%20Thermistor-TTF%20Series.pdf#page=1) 预留总长含脚 25 mm，外露脚长 5 ± 1 mm，中心距 1.80 ± 0.10 mm，膜宽上限 4.10 mm，厚度上限 0.60 mm。应核对实物脚宽、脚厚、感温区域及弯曲余量。
- 先用治具支撑未折的软板，将两脚搭焊到 F.Cu 的 0.90 × 1.50 mm 焊盘。TH1 不开钢网。焊接和检查完成后再组装电池。保留引脚过渡段，避免焊点受拉。桥接段折回后焊点朝背板，膜身沿 4.90 mm 宽短窗朝电芯内侧偏约 1.5°，末端约 6 mm 用 0.05 mm 绝缘导热胶贴平在电芯表面。
- 主板分压按 10 kΩ、B3450 设计。TTF 10 kΩ 的 B25/85 为 3435 K，选料需用实际阻温表校核 BQ25792 冷热保护和电芯允许温区。验证开短路、USB 充电、无线充电及 NFC 发场时的温度响应。

### 主板电池座二选一

在 KiCad 10 的装配变体中选择 `Flip3` 或 `PanelMate`，按同一个变体导出 BOM、贴片坐标和钢网。两个座共用电源和测温网络，同一块板只装一个座、接一颗 NTC。J3 的壳体覆盖 J2 和部分 J1 区域，J3 与 J2、J3 与 J1 的装配区重叠是有意设计的。

| 变体 | 电池座 | 测温 | R92 |
|---|---|---|---|
| 默认 | J2，505004-0812。主板正面朝上、USB 在左上时，排线从右侧接入。靠电池的 5、7 脚接正极，靠板内的 6、8 脚接地，1～4 脚各自悬空 | 软板装 TH1，感温端贴电芯，主板 J1 留空 | 不贴 |
| `Flip3` | 同默认，只用于已确认支持高压充电的电池包 | 同默认 | 贴 0 Ω，0402 |
| `PanelMate` | J3，HC-CB1.25-3AWT。1 接 TS，2 接正极，3 接地 | 使用包内 NTC，软板 TH1 不装，主板 J1 留空 | 不贴 |

J2 在主板正面旋转 +90°。排线在 H3 右侧折返，避开螺钉和天线净空区。试装时先留出电池定位余量，确认插头能平行对准座子，排线不受拉、不顶屏，再固定电池。接入主板前，用独立转接座确认插合、正负极和 NTC。连接器和装配变体不能证明电池的充电上限。J3 额定 1 A，校核时还要计入放电和 OTG 工况。

**R92 只标记装配选项。** 主板的 R92 接 U10 的 GPIO10，使用 [ERJ2GE0R00X](https://industrial.panasonic.com/ww/products/pt/general-purpose-chip-resistors/models/ERJ2GE0R00X) 或兼容的 0402 零欧电阻。R27、R83 也用紧凑型 0402 焊盘，两者仍为 10 kΩ、1%。投产前需由贴片厂核实装配间隙。

U10.16（GPIO10，`BAT_4V4_OPT_N`）只作上拉输入，禁止推挽输出。R92 将该脚短接到地。GPIO10 有上电低毛刺，固件须先限制在 4.20 V，等供电和上拉稳定后再读。未装、读取失败或电平不稳定时维持 4.20 V 上限。只有稳定低电平、已核实电池规格且换电保护有效时才允许 4.40 V。不可用 R92 代替电池识别。旧版 BMC 固件把 GPIO10 用作握手，移植时需改用本版的 GPIO8。装配选择本身不修改充电芯片寄存器。

**钢网只给选中的器件开孔。** 常规导出的锡膏层保留其他器件的开口，J1、J2、J3、R92 都不开孔。回流贴装时，用带 KiCad 10 `pcbnew` 模块的 Python 在仓库根目录运行下列命令之一。生成的两个文件分别替换同版的 F.Paste 和 B.Paste，不要叠加不同变体的钢网。

```sh
python3 pcb/mainboard/battery_stencil.py Default /tmp/epass-stencil
python3 pcb/mainboard/battery_stencil.py Flip3 /tmp/epass-stencil
python3 pcb/mainboard/battery_stencil.py PanelMate /tmp/epass-stencil
```

## 系统与固件

全志 D1s 运行 Linux，负责显示和应用。ESP32-C3 管理供电与充电，为 D1s 提供首级启动代码(SPL)，并承担蓝牙调试和 Wi-Fi 更新。旧版 CH32V006 侧板固件和 BQ25601 充电驱动不适用于本版 CH584F 和 BQ25792，接入电池前须核对引脚和充电寄存器。

- **D1s 系统**。Buildroot 集成 Linux 板级支持、启动组件、根文件系统及刷写工具。构建和刷写入口见固件仓库中的 `README.md` 与 `FLASHING.md`。[buildroot-next](https://github.com/rhodesepass/buildroot-next)
- **协处理器固件**。BMC 和侧键板固件独立维护，但会在 Buildroot 构建时一起编译，并打包。[bmc_fw](https://github.com/rhodesepass/bmc_fw) · [tp_fw](https://github.com/rhodesepass/tp_fw)
- **界面与应用**。主程序使用 DRM/KMS 和 LVGL 显示干员动画和菜单，电子书、视频播放器等附加应用单独维护。[drm_app_neo](https://github.com/rhodesepass/drm_app_neo) · [epass-applications](https://github.com/rhodesepass/epass-applications)

## 许可

本仓库的硬件设计，包括原理图、PCB 和机械结构，采用 CERN-OHL-P-2.0。[许可证全文](LICENSE)

ePass Next（电子通行证 Next）是《明日方舟》周边「通行认证」系列的非官方同人项目。《明日方舟》及其官方素材的相关权利归鹰角网络所有。
