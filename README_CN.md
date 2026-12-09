<div align="center">

# LocalizationPlus

**让 GTA VI 世界中的每一种声音，都有机会被听懂。**

面向全球玩家的实时音频识别与本地化字幕模块，覆盖游戏电台、音乐、路人对话和警用无线电。

[English](README.md) · [简体中文](README_CN.md)

[**下载 LocalizationPlus**](https://github.com/liusihang/Veyra-LocalizationPlus/releases) · [**下载字幕数据库**](https://github.com/liusihang/Veyra-LocalizationPlus/releases) · [**参与全球语言翻译计划**](https://github.com/liusihang/GTA6LocalizationPlus-Translations)

[![GitHub Stars](https://img.shields.io/github/stars/liusihang/Veyra-LocalizationPlus?style=flat-square&logo=github)](https://github.com/liusihang/Veyra-LocalizationPlus/stargazers)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue?style=flat-square)](LICENSE)
[![社区翻译](https://img.shields.io/badge/Translations-contributors_welcome-8A2BE2?style=flat-square)](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/CONTRIBUTING.md)

</div>

---

## 不止于主线剧情的字幕

游戏世界的故事不只发生在主线剧情里。电台主持人、歌曲、路人、电话和警用无线电都承载着自己的故事。但如果听不懂原本的语言，玩家就很容易错过这些内容。

**LocalizationPlus** 实时识别已收录的游戏音频，跟踪其播放进度，并同步显示原文与翻译字幕。

它是集成在 **[Veyra](https://github.com/Likely7/Veyra-NRVideo)** 中的本地化与字幕增强模块，基于 Veyra 的采集、播放和 GPU 渲染管线，增加音频识别、双语字幕和游戏专用 HUD。Veyra 自身的视频增强功能请见[上游项目](https://github.com/Likely7/Veyra-NRVideo)。

## LocalizationPlus 提供哪些功能

| 内容 | 功能 |
| --- | --- |
| **电台与播客** | 识别电台节目、访谈、谈话片段和播客，按时间轴显示对白和译文。 |
| **歌曲与歌词** | 识别已收录的曲目，逐句同步显示双语歌词，并提供独立的字体和布局设置。 |
| **NPC 对话** | 为路人闲聊、电话和环境对白显示字幕，支持结合场景补全部分简短回应。 |
| **警用无线电** | 匹配调度、警员和补充无线电播报，处理多路同时讲话，并以警情 HUD 展示车辆、地点和支援单位等信息。 |

字幕显示面向实时游戏画面设计：多个音频频道可以同时显示，歌词与对白采用不同的呈现规则。字幕模式、位置、缩放、同步偏移以及警用 HUD 布局都可以配置。

**识别原理**

```text
游戏 / 采集卡 / 播放器音频
              ↓
本地音频指纹匹配与复核
              ↓
匹配的录音 ID 和当前播放位置
              ↓
按时间轴读取字幕和选定语言包
              ↓
LocalizationPlus HUD，经 Veyra 渲染
```

音频识别在本地完成，使用预先建立的参考索引，不需要读取游戏内存、挂钩游戏文本，也不需要向云端上传音频。由于系统采用预建音频库匹配，而不是实时语音转写，只有已安装数据库覆盖的内容才能显示字幕。

## 全球语言翻译计划 · Global Translation Initiative

全球社区翻译集中在 **[GTA6LocalizationPlus-Translations](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** 仓库。原文、术语和语言包构建流程与播放器、识别引擎分开维护。你可以贡献一句对白、一首歌曲、一期电台节目，或参与某个语种的完整翻译。

- **四类内容：** 电台/播客、音乐、NPC 对话和警用无线电。
- **保留语境的翻译工作表：** 按节目、歌曲、对话或音轨分组的 TSV 文件，包含原文和简体中文参考。
- **可审核的 PR 流程：** 使用稳定的字幕 ID、术语表和自动化 Pull Request 校验。
- **版本化语言包：** 接受的翻译可构建为 SQLite 字幕数据库和可下载的语言包。

[语种配置](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/config/locales.json)目前列出了 **10 个开放社区贡献的目标语种**：简体中文、繁体中文、拉美西班牙语、西班牙语、巴西葡萄牙语、日语、韩语、法语、德语和俄语。已登记的语种不代表翻译全部完成，也不代表语言包已正式发布。

**[进入全球翻译仓库](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** · [贡献指南](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/CONTRIBUTING.md) · [术语表](https://github.com/liusihang/GTA6LocalizationPlus-Translations/tree/main/glossary) · [语言包发布页](https://github.com/liusihang/GTA6LocalizationPlus-Translations/releases)

### 四步参与翻译

1. **选择类别：** 下载[电台](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.radio.zip?raw=1)、[音乐](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.music.zip?raw=1)、[NPC](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.npc.zip?raw=1) 或[警频](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.police_unified.zip?raw=1)翻译工作包。
2. **结合上下文翻译：** 打开 `INDEX.tsv`，选定分组 TSV，仅填写标记为 `translate` 的行的 `translation` 列；`context-only` 行不修改。欢迎只提交部分译文。
3. **发起 Pull Request：** 在 Fork 中将修改后的 TSV 放入 `submissions/<locale>/`，不要改动原文、字幕 ID 或修订字段。
4. **校验与构建：** GitHub 自动检查提交内容；合并的译文进入后续数据库构建，并可随版本发布为语言包。

文件规范、语种代码及数据库兼容要求详见 [SPEC.md](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/SPEC.md)。

## LocalizationPlus 与 Veyra 的关系

| 项目 | 职责 |
| --- | --- |
| **[Veyra](https://github.com/Likely7/Veyra-NRVideo)** | 宿主播放器，提供视频播放、采集、串流、GPU 增强和渲染能力。 |
| **[LocalizationPlus（本仓库）](https://github.com/liusihang/Veyra-LocalizationPlus)** | Veyra 内的增强模块，负责音频识别、游戏字幕、歌词、警频 HUD 以及兼容播放器发行。 |
| **[全球语言翻译计划](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** | 社区翻译协作仓库，维护工作表、术语、审核流程和语言包。 |

LocalizationPlus 直接集成在 Veyra 中，因此本仓库包含上游 Veyra 代码。通用安装说明、GPU 功能和上游版本发布信息请查看 [Likely7/Veyra-NRVideo](https://github.com/Likely7/Veyra-NRVideo)。

## 开发、反馈与下载安全

- **文档：** [GameSub 多资源架构](scripts/gamesub/MULTI_RESOURCES.md) · [运行时与字幕集成](docs/RADIO_PODCAST_SUBTITLES.md) · [2.2.5 源码集成记录](docs/GAMESUB_BASE_2.2.5.md)
- **问题反馈：** 音频识别、安装或 HUD 问题请提交至 [LocalizationPlus Issues](https://github.com/liusihang/Veyra-LocalizationPlus/issues)；翻译与术语问题请提交至 [Translations Issues](https://github.com/liusihang/GTA6LocalizationPlus-Translations/issues)。
- **下载安全：** 只从上方链接的 GitHub Releases 下载程序和数据库；单独下载 Veyra 请使用 [Likely7 官方发行页](https://github.com/Likely7/Veyra-NRVideo/releases)，安装前核对 SHA-256。
- **许可与声明：** [GPL-3.0](LICENSE) · [NOTICE](NOTICE.md) · [第三方声明](THIRD_PARTY_NOTICES.md)

LocalizationPlus 是面向 Veyra 的社区开发增强模块，并非 Rockstar Games 或 Take-Two Interactive 的官方功能，也未获得其认可。GTA 及相关商标属于各自权利人。
