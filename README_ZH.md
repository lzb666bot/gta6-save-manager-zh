# GTA 6 Enhanced Save Manager v4.3.0 简体中文汉化版

基于 **[Observe-1/gta6-auto-n-save-manager](https://github.com/Observe-1/gta6-auto-n-save-manager) v4.3.0**（MIT）的界面汉化版。仅翻译界面可见文案与字体，不改存档管理、归档、校验和读写逻辑。

- 上游仓库：<https://github.com/Observe-1/gta6-auto-n-save-manager>
- 上游版本：`v4.3.0`
- 许可证：MIT（原始版权声明保留在 [LICENSE](LICENSE)）

---

## 下载与安装

预编译文件见 GitHub **Releases** 附件 `GTA6SaveManager.asi`（1,240,576 字节，SHA-256 `226ACAD444E13A571194E391DF9C303CA96C206851F7CF76804196307077C242`），校验信息同时保存在 [`release/SHA256SUMS.txt`](release/SHA256SUMS.txt)。也可以按下方“构建”一节从源码自行编译。

安装：把 `GTA6SaveManager.asi` 复制到运行器的 VISE 插件目录（例如 VODKA 的 `plugins\` 目录），覆盖原版同名文件即可，配置 `GTA6SaveManager.ini` 无需改动。

运行后按 `F2` 打开界面（默认热键，可在设置里改）。

## 汉化范围

- **界面文案**：标题、4 个标签页（存档 / 自动存档 / 历史 / 设置）、筛选器、按钮、悬停说明、详情面板、数据统计标签、元数据抽屉、大图预览 Lightbox、状态栏提示。
- **提示与弹窗**：toast 弹窗、自动存档状态、读档/撤销/清空回收站/上限调整/校验/去重/刷新等操作的结果提示。
- **字体**：8 处 `Segoe UI` → `Microsoft YaHei UI`（GDI+ `CreateFontW`）；原 `DrawTextUtf8` 已走 UTF-8 → UTF-16，无需改渲染。
- **保留不译**（逻辑键 / 持久化值 / 外部数据）：
  - `category` 值：`Manual`、`GTA Autosave`、`Mod Autosave`、`Mission Backup`、`Pre-Swap Backup` 等
  - 归档 `notes` / `tags`（分类逻辑依赖，如 `Manual Snapshot`、`Silent Timed Autosave`）
  - `Unbound`、`Verified`、`Disabled`、`Missing`、`Mismatch` 等状态/判等字符串
  - 筛选逻辑键 `"All"/"Favorites"/"Manual"/"GtaAuto"/"ModAuto"`、按钮 id、INI 节名与键、JSON 字段、路径、日志
  - 按键名（F2/F8/Insert/Home/End/Pause/ScrollLock 等；UI 上 `Unbound` 按钮显示为“未绑定”）
  - 游戏内任务/地点/车辆/天气等来自存档数据的动态内容保持原样
- **测试**：`test_native.cpp` 中 2 处对 `VerifyAllArchives` / `DeduplicateUnlocked` 返回文本的断言随译文同步更新（`"0 不一致"`、`"已将"`），判定语义不变。

## 改动文件

| 文件 | 说明 |
| :--- | :--- |
| `native_asi/ui_overlay.h` | 界面全部可见文案（274 处）+ 字体替换 |
| `native_asi/save_manager.h` | toast / 自动存档状态 / 错误提示文案（44 处） |
| `native_asi/test_native.cpp` | 2 处输出断言随中文输出更新 |
| `tools/patch_ui_zh.py`、`tools/patch_sm_zh.py` | 可复现的汉化补丁脚本（对原始 v4.3.0 源码运行） |
| `localization.patch` | 相对上游 v4.3.0 的完整 unified diff |
| `release/` | 预编译产物校验值（`SHA256SUMS.txt`）；`GTA6SaveManager.asi` 二进制作为 Release 附件提供 |

## 构建

工具链：**LLVM-MinGW**（clang++ / windres，本次使用 `llvm-mingw-20261215-ucrt-x86_64`），另需 Python（PE checksum 修补脚本）。

在仓库根目录执行（确保 `clang++`、`windres`、`python` 在 `PATH` 中）：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\native_asi\build_native.ps1
```

脚本会生成 `native_asi\vehicle_catalog.h`、编译 `dist\GTA6SaveManager.asi`、修补 PE checksum，并运行 `test_native`。本次构建全部 15 项测试通过（`ALL_NATIVE_ASI_TESTS_PASSED`）。

从上游原始 v4.3.0 源码重新应用汉化：

```powershell
python tools\patch_ui_zh.py   # 274 pairs
python tools\patch_sm_zh.py   # 44 pairs + test assertions
```

两个脚本均会校验每处匹配计数（0 或多余匹配直接报错退出），对上游原版 v4.3.0 源码可复现出与本仓库完全一致的三个文件。

## 已知限制

- 沿用英文版控件矩形宽度，中文一般更短；若个别文案在低分辨率下截断，欢迎提 issue。
- 存档元数据抽屉里的“备注”仍会显示归档时写入的英文标记（如 `Manual Snapshot (Save Now)`），因为分类逻辑依赖这些字符串，未做翻译。
- 本仓库未修改 Python 桌面版/Companion 应用（上游原样）。

## 版权与致谢

- 原始项目：**Observe-1 / gta6-auto-n-save-manager**，MIT License，版权声明见 [LICENSE](LICENSE) 与 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
- 本仓库仅包含简体中文界面汉化及其补丁，同样以 MIT License 发布。
