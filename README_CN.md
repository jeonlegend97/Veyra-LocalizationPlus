<div align="center">

# LocalizationPlus

**让 GTA VI 世界中的每一种声音，都有机会被听懂。**

面向全球玩家的实时音频识别与本地化字幕系统：从游戏电台、音乐歌词到路人对话和警用无线电。

[English](README.md) · [简体中文](README_CN.md)

[**下载 LocalizationPlus**](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/v2.2.x-LocalizationPlus-v2) · [**下载字幕数据库**](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/localizationplus-db-2026.12.7) · [**参与全球语言翻译计划**](https://github.com/liusihang/GTA6LocalizationPlus-Translations)

[![GitHub Stars](https://img.shields.io/github/stars/liusihang/Veyra-LocalizationPlus?style=flat-square&logo=github)](https://github.com/liusihang/Veyra-LocalizationPlus/stargazers)
[![GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue?style=flat-square)](LICENSE)
[![欢迎参与翻译](https://img.shields.io/badge/Global_Translations-Contributors_Welcome-8A2BE2?style=flat-square)](https://github.com/liusihang/GTA6LocalizationPlus-Translations)

</div>

---

## 不止于主线剧情的本地化

真正鲜活的游戏世界不只有主线任务。电台主持人的访谈、播客故事、歌曲歌词、路人之间的闲聊，以及警用无线电中的每一条播报，都在构成 GTA VI 的世界。但语言障碍常常让玩家错过这些内容。

**LocalizationPlus 希望把这些声音变成玩家能够理解的字幕。** 它识别已收录的游戏音频、定位播放进度，并显示同步的原文与译文。我们的目标不是只翻译菜单或过场动画，而是让不同语言的玩家都能更完整地体验游戏世界。

**LocalizationPlus 是集成在 [Veyra](https://github.com/Likely7/Veyra-NRVideo) 中的游戏字幕与本地化增强模块。** 它基于 Veyra 的采集、播放和 GPU 渲染能力，增加游戏音频识别、字幕匹配、专用 HUD 和多语言内容支持。LocalizationPlus 与 Veyra 的播放器协同运行，而不是一个需要单独启动的播放器。Veyra 自身的视频增强功能请见[官方仓库](https://github.com/Likely7/Veyra-NRVideo)。

## 我们实现了什么

| 内容 | LocalizationPlus 功能 |
| --- | --- |
| **电台与播客** | 识别已收录的电台节目、访谈、谈话片段和播客，按音频时间轴显示原文与译文。 |
| **歌曲与歌词** | 识别支持的曲目，逐句同步展示歌词；具有独立的字体、位置、双语和滚动显示设计。 |
| **NPC 对话** | 为已收录的路人闲聊、电话与环境对白显示字幕，并利用场景上下文补全部分短回应。 |
| **警用无线电** | 识别调度、警员和补充无线电播报；支持多路同时讲话，并根据已确认的播报信息展示车辆、地点、支援单位等警情卡片。 |

字幕与歌词有独立的显示策略，能够与警频信息共存。在支持的版本中，字幕直接进入 Veyra 的视频/HUD 渲染管线，而不是在画面上额外覆盖一个独立窗口。可以按需调整字幕模式、位置、字号、同步偏移，以及警情卡片的详细程度和布局。

**工作原理**

```text
游戏 / 采集卡 / 播放器音频
              ↓
本地音频指纹匹配与专用核验
              ↓
识别录音 ID 和当前播放位置
              ↓
按时间轴读取原文、译文与语言包
              ↓
LocalizationPlus HUD → Veyra 画面
```

识别依靠**预先建立、版本兼容的参考音频和字幕库**，在本地完成，不需要读取游戏内存，也不要求将游戏声音发送到云端进行实时翻译。它不是能自动理解任意未知语音的通用实时翻译器；未收录的内容可能无法显示字幕，实际效果取决于资源覆盖、版本和混音条件。

## 全球语言翻译计划 · Global Translation Initiative

### 同一个游戏世界，让更多语言的玩家共同理解

我们为全球翻译协作建立了专门的仓库：

**[GTA6LocalizationPlus-Translations — 全球语言翻译协作计划](https://github.com/liusihang/GTA6LocalizationPlus-Translations)**

翻译者不必修改 Veyra 播放器代码，也不需要接触音频识别算法。**本仓库维护集成在 Veyra 中的识别、字幕和 HUD 功能；翻译协作仓库负责原文、社区译文、术语、审核流程和语言包。**

- **四类翻译资源：** 电台/播客、音乐歌词、NPC 对话、警用无线电。
- **按语境整理的翻译工作表：** 根据节目、歌曲、对话或音轨分组，提供英文原文、简中参考与上下文。
- **可审核的社区协作：** 使用稳定的字幕 ID、原文修订号、术语表和 Pull Request 自动检查。
- **版本化的语言包：** 审核通过的译文能够构建为与识别资源匹配的 SQLite 字幕数据库与语言包。

当前[语种配置](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/config/locales.json)登记了 **10 个目标语言代码**：简体中文、繁体中文、拉美西班牙语、西班牙语、巴西葡萄牙语、日语、韩语、法语、德语和俄语。**登记目标语种不代表对应字幕已经全部翻译，更不代表语言包已经发布。** 我们欢迎这些语种及后续更多语言的贡献者加入。

[**进入全球翻译仓库**](https://github.com/liusihang/GTA6LocalizationPlus-Translations) · [贡献指南](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/CONTRIBUTING.md) · [术语库](https://github.com/liusihang/GTA6LocalizationPlus-Translations/tree/main/glossary) · [语言包发布页](https://github.com/liusihang/GTA6LocalizationPlus-Translations/releases)

### 如何参与翻译

1. **选择内容。** 下载[电台](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.radio.zip)、[歌曲](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.music.zip)、[NPC](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.npc.zip) 或[警频](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.police_unified.zip)翻译工作包。
2. **根据上下文翻译。** 打开 ZIP 中的 `INDEX.tsv`，选择对应的 TSV，只填写标记为 `translate` 的行的 `translation` 列；`context-only` 行用于理解语境。只翻译一部分也可以提交。
3. **提交到目标语种。** 将原文件上传到自己 Fork 中的 `submissions/<locale>/`，保留原文、`cue_id` 和修订字段，然后发起 Pull Request。
4. **自动检查与审核。** GitHub 校验格式和修订号，生成数据库预览。审核接受的译文进入后续正式数据库构建；版本发布时可生成对应语言包。

翻译文件格式、语言代码、兼容性和发行约定详见[翻译项目规范](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/SPEC.md)。语言包与音频识别数据库相互独立，但需要对应正确的资源修订号。

## 下载与安装

**适用平台：Windows x64，需使用兼容的 NVIDIA 或 AMD 播放器版本。**

1. **下载播放器。** 从 [LocalizationPlus v2 播放器发行页](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/v2.2.x-LocalizationPlus-v2) 根据显卡选择 NVIDIA/AMD 便携包，完整解压到新的可写目录，运行 `Veyra.exe`。它已集成 LocalizationPlus，不需要再安装第二套 Veyra。
2. **下载识别和字幕数据库。** 在 [2026 年 12 月 7 日数据库发行页](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/localizationplus-db-2026.12.7) 下载 Radio、Music、NPC、Police 四个 ZIP，解压到同一个**空目录**，组合出完整的 `GameSub/` 资源目录。
3. **安装资源。** 完全退出播放器，备份现有 `GameSub` 数据，按照[数据库发行说明](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/localizationplus-db-2026.12.7)替换相应资源，避免混用不同版本。首次还原和校验需要额外空间，发行说明建议至少预留 **12 GiB**。
4. **开启字幕。** 启动播放器，在 **「设置 → 游戏字幕增强」** 中启用。部分兼容版本支持 **Shift+F7** 快捷键及字幕显示选项。

**注意版本区别：** 目前发布的 v2 播放器包基于 Veyra **2.2.2 / 2.2.4**，而本仓库 `main` 源码包含基于 **2.2.5** 的后续集成工作。源码更新不代表已安装的播放器或发行包自动升级。请以实际下载的 Release 说明为准，配套使用程序和资源。

**其他语言包：** 兼容语言包发布后可从[翻译仓库 Releases](https://github.com/liusihang/GTA6LocalizationPlus-Translations/releases)下载。跨仓库规范约定语言资源位于 `GameSub/languages/<locale>/`；独立语言选择和各频道语言设置是否可用，取决于播放器的实际发行版本。翻译仓库尚无语言包时，仍可使用这里发布的现有简繁字幕数据库。

## Veyra、LocalizationPlus 与全球翻译计划的关系

| 项目 | 职责 |
| --- | --- |
| **[Veyra 官方项目](https://github.com/Likely7/Veyra-NRVideo)** | 提供视频播放、采集、串流、GPU 增强与渲染能力，是 LocalizationPlus 的宿主播放器。 |
| **[LocalizationPlus（本仓库）](https://github.com/liusihang/Veyra-LocalizationPlus)** | 集成在 Veyra 中的音频识别、游戏字幕、歌词、警频 HUD 与本地化增强模块，并提供相应组件和兼容发行包。 |
| **[全球语言翻译计划](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** | 面向各语种贡献者的翻译工作表、社区审核、术语库和语言包生成协作仓库。 |

LocalizationPlus 的功能直接集成到 Veyra 播放器中，本源码仓库包含相应的 Veyra 源码与增强模块代码。Veyra 本体及其原始作者的贡献归属于上游项目。通用的视频增强介绍、硬件要求和 Veyra 更新日志请查看[官方 README](https://github.com/Likely7/Veyra-NRVideo)。

## 开发、反馈与下载安全

- [GameSub 多资源架构](scripts/gamesub/MULTI_RESOURCES.md) · [运行时与字幕接入文档](docs/RADIO_PODCAST_SUBTITLES.md) · [2.2.5 源码集成记录](docs/GAMESUB_BASE_2.2.5.md)
- 识别、安装、HUD 问题请到 [LocalizationPlus Issues](https://github.com/liusihang/Veyra-LocalizationPlus/issues)；翻译、术语和多语言问题请到 [Translations Issues](https://github.com/liusihang/GTA6LocalizationPlus-Translations/issues)。
- **只从上述官方 GitHub Releases 下载文件。** 单独下载 Veyra 时请使用 [Likely7 官方发行页](https://github.com/Likely7/Veyra-NRVideo/releases)，并核对提供的 SHA-256。
- 代码许可及第三方声明：[GPL-3.0](LICENSE)、[NOTICE](NOTICE.md)、[第三方声明](THIRD_PARTY_NOTICES.md)。

LocalizationPlus 是面向 Veyra 的社区增强模块，并非 Rockstar Games 或 Take-Two Interactive 的官方功能，也未获得其官方认可。相关游戏名称和商标属于各自权利人。
