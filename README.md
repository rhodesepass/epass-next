# ePass Next · 明日方舟电子通行证 Next

ePass Next(电子通行证 Next) 是一款以手机游戏《明日方舟》的周边「通行认证」系列为灵感的电子挂牌，延续了初代电子通行证项目。它用 720 × 1280 的竖屏播放干员动画，侧边有独立电源键和六电极触摸滑条，可用滑动和轻触操作菜单。设备端还可运行电子书、视频播放器等应用。[初代硬件](https://github.com/rhodesepass/hardware)

本仓库维护 ePass Next 的硬件设计源文件，包括主板、FR4 侧键板、共用 KiCad 库及 FreeCAD 整机装配。

## 硬件工程

- **主板 R0.6**，丝印 `r0.6 1130`。主处理器为全志 D1s，板上还设计了 ESP32-C3 管理控制器、SPI NAND、TF 卡、显示、音频和 USB-C 电路。[KiCad 主板工程](pcb/mainboard/pcb.kicad_pro)
- **FR4 侧键板 R0.3**，集成 CH32V006、六电极触摸滑条和独立机械电源键。[KiCad 侧键板工程](pcb/fr4_side_keys/fr4_side_keys.kicad_pro)
- **机械结构**。用 FreeCAD 打开整机装配。[整机装配](mech/case-current-clean.FCStd)

两块板使用 KiCad 10，工程内的库表通过相对路径加载 [`pcb/pcb_common`](pcb/pcb_common) 中的自定义符号、封装和 3D 模型。标准封装使用 KiCad 10 随附的 3D 模型库。

## 系统与固件

全志 D1s 运行 Linux，负责显示和应用。ESP32-C3 管理供电与充电，为 D1s 提供首级启动代码(SPL)，并承担蓝牙调试和 Wi-Fi 更新。CH32V006 采集触摸滑条，通过 I²C 向主处理器报告输入。

- **D1s 系统**。Buildroot 集成 Linux 板级支持、启动组件、根文件系统及刷写工具。构建和刷写入口见固件仓库中的 `README.md` 与 `FLASHING.md`。[buildroot-next](https://github.com/rhodesepass/buildroot-next)
- **协处理器固件**。BMC 和侧键板固件独立维护，但会在 Buildroot 构建时一起编译，并打包。[bmc_fw](https://github.com/rhodesepass/bmc_fw) · [tp_fw](https://github.com/rhodesepass/tp_fw)
- **界面与应用**。主程序使用 DRM/KMS 和 LVGL 显示干员动画和菜单，电子书、视频播放器等附加应用单独维护。[drm_app_neo](https://github.com/rhodesepass/drm_app_neo) · [epass-applications](https://github.com/rhodesepass/epass-applications)

## 许可

本仓库的硬件设计，包括原理图、PCB 和机械结构，采用 CERN-OHL-P-2.0。[许可证全文](LICENSE)

ePass Next（电子通行证 Next）是《明日方舟》周边「通行认证」系列的非官方同人项目。《明日方舟》及其官方素材的相关权利归鹰角网络所有。
