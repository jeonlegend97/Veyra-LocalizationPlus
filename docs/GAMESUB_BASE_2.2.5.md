# Veyra 2.2.5 基底升级

日期：2026-12-08。

## 主线与来源

- 官方版本：`v2.2.5`，提交 `4be50a12a51dbb874a9f973ce7451ea610d8d710`。
- 自有功能基线：GitHub `main`，提交 `feab65c4dd46d5e2e627f53afda60c850f6b4051`。
- 原本机 `main`：`a086e49a4e8dfd1e6697388f5852889e51cd35d2`，提交历史保留为祖先。
- 更新后的本机 `main` 工作区：`/Users/liusihang/.codex/worktrees/veyra-main-225-261208/Veyra-GameSub`。
- 原工作区仍位于 `/Users/liusihang/.codex/worktrees/veyra-version-223/Veyra-GameSub`。其既有未提交内容保留在 `codex/main-local-before-225-20261208`，未强制覆盖或清理。

## 合并决定

播放器、增强、补帧、GPU 字幕、录制、即时回放、虚拟摄像机、启动和缓存清理由官方 2.2.5 实现负责。原私有 `PreviewHud` 渲染器、着色器和桥接入口已被官方 `GpuOverlayCompositor` / `RecordingHudRenderer` 管线替换。CMake、EngineController、VideoPresenter 和主程序入口与官方标签一致。

保留电台/播客、NPC、歌曲歌词、并发警频、警情语义与重置、短音频间隙连续性、在线更新、独立 HUD 包、便携增量更新与回滚。保留自定义 HUD 编辑器及五模块布局、警情卡和警频独立位置。将原工作区尚未提交的分频道语言选择接入新主线，四频道可独立设置并跟随默认值。

原 HDR 100/203 尼特设置接入官方 GPU 合成器：继续默认 203 尼特，只在预览 GameSub 层传递选定值；经典字幕、SDR 像素、录制及虚拟摄像机使用官方路径与默认值。常量缓冲区仍为 12 个 32-bit 值。便携增量打包器增加显式 `--version 2.2.5`，继续校验准确底包并保护数据库、设置及用户布局。

官方修改了 NPC packed 资源的发现时机：清单仍为 landmark，打开库时识别 packed sidecar。本次仅更新相应旧测试断言，实际加载、原生查询与索引检验仍执行。

## 本次验证

- Python 3.12 + 本机编译的 gamesub_compat：456 项后端测试，451 通过、5 跳过、0 失败。覆盖匹配、NPC、警频、音频间隙、更新与回滚。测试使用独立数据目录；资源打包测试额外从 GTA6Sub/scripts 读取既有工具。
- Qt Quick 6.12.1 软件后端：17 组当前功能检查通过，包含实际设置、独立语言、启动/清空/切页/缩放、显示与捕获状态分流、自定义布局、歌词和警频。布局覆盖七种视口；100 尼特设置不会传入捕获状态。
- C++20：112 项 GPU 叠加数据合同、21 项视频几何、GameSub 字幕策略、8 项资源路径检查通过。
- 独立显示与后端源码 ZIP 打包、目录和内容检查通过。
- `git diff --check` 通过。官方 2.2.5、远端主线与原本机 main 均作为当前 main 的祖先。

以下旧显示测试仍失败，已分别在升级前的 origin/main 或官方 v2.2.5 原版复现；未通过改变官方实现来迎合旧断言：

| 测试 | 失败内容 | 对照 |
| --- | --- | --- |
| test_dialogue_captions | 歌词空档邻句可见性 | 官方 v2.2.5 同一断言失败 |
| test_video_overlay | 旧的多项几何、情报与显示合同 | 官方原版亦失败；独立启动/显示/录制/虚拟摄像机状态检查通过 |
| test_police_display_modes | 仍寻找合并前的统一位置设置行 | 升级前 origin/main 同样失败；实际完整设置检查通过 |
| test_police_side_motion | 对显式清空仍要求保留旧警情色彩 | 升级前 origin/main 同样失败；警情重置、动效及并发检查通过 |
| test_police_unexposed_layout | 右下镜像后仍断言原来的行顺序 | 升级前 origin/main 同样失败；独立位置与自定义布局检查通过 |
| test_video_hud_package | 固定要求旧包恰好 7 个文件 | 升级前 origin/main 同样失败；实际打包包含字体、编辑器与预览资源 |

本轮为源码升级，未编译 Windows 主程序、未验证 D3D12/HDR 实机像素、OBS/采集卡或游戏运行效果，未生成新安装/便携运行包。官方发布页或历史硬件测量不能代替本轮验收。

本机详细日志与基线对照：`/Users/liusihang/Documents/ChatGPT/GTA6Sub/local/main-225-upgrade-20261208/`。
