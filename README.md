<div align="center">

# LocalizationPlus

**Making the voices of GTA VI understandable — one language at a time.**

Audio-driven, real-time subtitles for the conversations, music and broadcasts that bring a game world to life.

[English](README.md) · [简体中文](README_CN.md)

[**Download LocalizationPlus**](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/v2.2.x-LocalizationPlus-v2) · [**Get subtitle databases**](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/localizationplus-db-2026.12.7) · [**Join the Global Translation Initiative**](https://github.com/liusihang/GTA6LocalizationPlus-Translations)

[![GitHub Stars](https://img.shields.io/github/stars/liusihang/Veyra-LocalizationPlus?style=flat-square&logo=github)](https://github.com/liusihang/Veyra-LocalizationPlus/stargazers)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue?style=flat-square)](LICENSE)
[![Community translations](https://img.shields.io/badge/Translations-contributors_welcome-8A2BE2?style=flat-square)](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/CONTRIBUTING.md)

</div>

---

## Beyond mission subtitles

A game world is more than its main story. Radio hosts, songs, pedestrians, phone calls and police dispatches tell stories of their own — but much of that audio is difficult to follow when you do not speak its original language.

**LocalizationPlus brings those voices into the picture.** It recognizes known audio in the game, follows its playback position and displays synchronized source-language and translated subtitles. The goal is to make more of GTA VI accessible to players worldwide, not just translate a menu or a cutscene.

**LocalizationPlus is a game-subtitle and localization enhancement module integrated into [Veyra](https://github.com/Likely7/Veyra-NRVideo).** It builds on Veyra's capture, playback and GPU rendering capabilities to add game-audio recognition, synchronized subtitles, dedicated HUD elements and multilingual content support. It runs within the Veyra player, not as a separate application. For Veyra's general video-enhancement features, see the [upstream project](https://github.com/Likely7/Veyra-NRVideo).

## What LocalizationPlus adds

| Experience | LocalizationPlus features |
| --- | --- |
| **Radio & podcasts** | Recognizes prepared broadcasts, interviews, talk segments and podcast episodes; displays time-aligned dialogue and translations. |
| **Music & lyrics** | Identifies supported tracks and shows line-synchronized lyrics with dedicated typography, placement and bilingual display. |
| **NPC dialogue** | Subtitles for supported pedestrian conversations, phone calls and ambient interactions, with scene-aware continuation for short replies. |
| **Police radio** | Matches dispatch, officers and supplementary radio traffic; supports overlapping transmissions and a contextual incident HUD for confirmed information such as vehicles, locations and responding units. |

The display is designed for actual gameplay: multiple audio sources can coexist, lyrics and speech have separate presentation rules, and subtitles are drawn into the Veyra video/HUD pipeline in supported builds. Subtitle modes, positions, scale and timing can be adjusted; the police panel has its own layout and detail settings.

**How recognition works**

```text
Game / capture / playback audio
            ↓
Local audio fingerprint matching + resource-specific verification
            ↓
Recognized recording ID and playback position
            ↓
Timestamped subtitles + selected language resources
            ↓
LocalizationPlus HUD, rendered through Veyra
```

Recognition runs locally against **prepared, compatible reference libraries**. It does not require reading game memory, intercepting in-game text, or sending audio to a cloud translation service. It is not a universal live speech translator: material outside the installed recognition and subtitle libraries may have no captions. Resource coverage and accuracy depend on the installed version and audio conditions.

## Global Translation Initiative

### One game world. Many languages. Built together.

**[GTA6LocalizationPlus-Translations](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** is the dedicated repository for our international community translation initiative. This repository contains LocalizationPlus's Veyra-integrated recognition, subtitle and HUD code; **the Translations repository coordinates source transcripts, community contributions, terminology, review and language-pack workflows**.

The translation workflow is designed so that people can contribute a single line, one song, one radio show or a complete language — without developing the recognition engine.

- **Four translation areas:** radio/podcasts, music, NPC dialogue and police radio.
- **Context-preserving worksheets:** grouped by episode, song, conversation or audio track, with the original text and Simplified Chinese reference.
- **Reviewable contributions:** stable cue IDs, source revisions, terminology references and GitHub pull-request checks.
- **Reproducible language packs:** validated submissions can be assembled into version-matched SQLite subtitle databases and language bundles.

The [locale registry](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/config/locales.json) currently defines **10 target locale codes**: Simplified and Traditional Chinese, Latin American and general Spanish, Brazilian Portuguese, Japanese, Korean, French, German and Russian. **A registered locale is an invitation to contribute, not a claim that its translation is complete or that a pack is already released.**

**[Explore the translation project](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** · [Contribution guide](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/CONTRIBUTING.md) · [Official & community terminology](https://github.com/liusihang/GTA6LocalizationPlus-Translations/tree/main/glossary) · [Language-pack releases](https://github.com/liusihang/GTA6LocalizationPlus-Translations/releases)

### Contribute in four steps

1. **Choose a category:** download a [radio](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.radio.zip), [music](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.music.zip), [NPC](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.npc.zip) or [police-radio](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.police_unified.zip) translation worksheet.
2. **Translate with context:** open `INDEX.tsv`, select a grouped TSV, and fill only `translation` on rows marked `translate`. Leave `context-only` lines untouched; partial submissions are welcome.
3. **Submit your language:** upload the same TSV to `submissions/<locale>/` in your fork and open a pull request. Preserve the source text, cue IDs and revision fields.
4. **Review and publish:** GitHub validates the submission and builds a preview. Accepted translations are incorporated into approved database builds; tagged releases can publish versioned packs.

All file rules, language codes and pack compatibility requirements are documented in the [Translations specification](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/SPEC.md). Language packs are separate from audio-recognition data and must match the corresponding resource/audio revision.

## Download & install

**Windows x64 — compatible NVIDIA or AMD player build required.**

1. **Get the player:** choose a matching NVIDIA/AMD portable package from [LocalizationPlus player v2](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/v2.2.x-LocalizationPlus-v2). Extract it into a new, writable folder and run `Veyra.exe`. This is a LocalizationPlus-enabled Veyra build; you do not need to install a second Veyra copy for this package.
2. **Get the recognition and subtitle resources:** download the four packages (Radio, Music, NPC, Police) from the [December 7 database release](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/localizationplus-db-2026.12.7). Extract all four into the same *empty* staging directory to assemble one `GameSub/` resource tree.
3. **Install the resources:** close the player, back up any existing `GameSub` data, and follow the [database release's replacement procedure](https://github.com/liusihang/Veyra-LocalizationPlus/releases/tag/localizationplus-db-2026.12.7) to merge the new resources without mixing revisions. First-run unpacking and validation require additional free disk space (the release recommends at least **12 GiB**).
4. **Enable subtitles:** launch the player and open **Settings → Game Subtitle Enhancement** (Chinese UI: **设置 → 游戏字幕增强**). Supported player builds also offer **Shift+F7** and display/language settings.

The currently published v2 player packages are based on Veyra **2.2.2 / 2.2.4**; the `main` source tree also contains newer **2.2.5-based integration work**. A source update does **not** mean an installed player or downloadable binary has already been updated. Match components and databases to the compatibility notes of the release you actually use.

**Future and community language packs:** when a compatible pack is published in [Translations Releases](https://github.com/liusihang/GTA6LocalizationPlus-Translations/releases), follow that pack's instructions. The cross-repository format places locale resources under `GameSub/languages/<locale>/`; support for per-channel/independent language selection depends on the installed player build. Do not mistake an empty language-pack Releases page for a missing player download.

## How LocalizationPlus fits into Veyra

| Project | Responsibility |
| --- | --- |
| **[Veyra](https://github.com/Likely7/Veyra-NRVideo)** | The host player: video playback, capture, streaming, GPU enhancement and rendering. |
| **[LocalizationPlus (this repository)](https://github.com/liusihang/Veyra-LocalizationPlus)** | An enhancement module within Veyra for audio recognition, game subtitles, lyrics, police HUD and localization, plus compatible components and releases. |
| **[Global Translation Initiative](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** | A collaboration repository for translators: worksheets, community review, terminology and language-pack generation. |

LocalizationPlus works inside the Veyra player, so this source repository contains Veyra code alongside the enhancement module. Credit for the upstream player belongs to its original authors. For Veyra's general installation, GPU features and release notes, use the [official Veyra project](https://github.com/Likely7/Veyra-NRVideo).

## Development, issues & safety

- [GameSub multi-resource architecture](scripts/gamesub/MULTI_RESOURCES.md) · [Runtime and subtitle integration](docs/RADIO_PODCAST_SUBTITLES.md) · [2.2.5 source integration notes](docs/GAMESUB_BASE_2.2.5.md)
- [LocalizationPlus issues](https://github.com/liusihang/Veyra-LocalizationPlus/issues) for recognition, installation and HUD problems; [Translations issues](https://github.com/liusihang/GTA6LocalizationPlus-Translations/issues) for translation and terminology work.
- **Download only from the project GitHub Releases linked above.** For upstream Veyra binaries, use [Likely7's official Releases](https://github.com/Likely7/Veyra-NRVideo/releases). Check provided SHA-256 checksums before installing.
- Source licensing and third-party attributions: [GPL-3.0](LICENSE), [NOTICES](NOTICE.md), [third-party notices](THIRD_PARTY_NOTICES.md).

LocalizationPlus is a community-developed enhancement module for Veyra, not an official Rockstar Games or Take-Two Interactive feature and not endorsed by either company. GTA and related names belong to their respective owners.
