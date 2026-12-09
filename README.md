<div align="center">

# LocalizationPlus

**Making the voices of GTA VI understandable — one language at a time.**

Audio-driven, real-time subtitles for the conversations, music, and broadcasts that bring a game world to life.

[English](README.md) · [简体中文](README_CN.md)

[**Download LocalizationPlus**](https://github.com/liusihang/Veyra-LocalizationPlus/releases) · [**Get subtitle databases**](https://github.com/liusihang/Veyra-LocalizationPlus/releases) · [**Join the Global Translation Initiative**](https://github.com/liusihang/GTA6LocalizationPlus-Translations)

[![GitHub Stars](https://img.shields.io/github/stars/liusihang/Veyra-LocalizationPlus?style=flat-square&logo=github)](https://github.com/liusihang/Veyra-LocalizationPlus/stargazers)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue?style=flat-square)](LICENSE)
[![Community translations](https://img.shields.io/badge/Translations-contributors_welcome-8A2BE2?style=flat-square)](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/CONTRIBUTING.md)

</div>

---

## Beyond mission subtitles

A game world is more than its main story. Radio hosts, songs, pedestrians, phone calls, and police dispatches all carry stories of their own — yet most of that audio is easy to miss when you don't speak the original language.

**LocalizationPlus** recognizes known game audio in real time, tracks its playback position, and displays synchronized original and translated subtitles.

It is built as a localization and subtitle enhancement module inside **[Veyra](https://github.com/Likely7/Veyra-NRVideo)**, using Veyra's capture, playback, and GPU rendering pipeline to add audio recognition, bilingual subtitles, and game-specific HUD overlays. For Veyra's general video-enhancement features, see the [upstream project](https://github.com/Likely7/Veyra-NRVideo).

## What LocalizationPlus adds

| Experience | Features |
| --- | --- |
| **Radio & podcasts** | Recognizes broadcasts, interviews, talk segments, and podcast episodes with time-aligned dialogue and translations. |
| **Music & lyrics** | Identifies music tracks and displays line-synchronized bilingual lyrics with dedicated typography and placement. |
| **NPC dialogue** | Subtitles pedestrian conversations, phone calls, and ambient interactions, with scene-aware continuation for short replies. |
| **Police radio** | Matches dispatch, officer, and supplementary traffic; handles overlapping transmissions and renders a contextual incident HUD for vehicles, locations, and responding units. |

The overlay is built for live gameplay: multiple audio channels can coexist on screen, lyrics and speech use separate presentation rules, and subtitle mode, position, scale, timing, and police-HUD layout are all configurable.

**How recognition works**

```text
Game / capture / playback audio
            ↓
Local audio fingerprint matching + verification
            ↓
Matched recording ID and playback position
            ↓
Timestamped subtitles + selected language pack
            ↓
LocalizationPlus HUD, rendered in Veyra
```

Recognition runs entirely locally against indexed reference libraries — no game memory reading, text hooking, or cloud audio uploads. Because it matches pre-indexed audio rather than performing live speech-to-text, only content covered by the installed database is subtitled.

## Global Translation Initiative

Community translation lives in **[GTA6LocalizationPlus-Translations](https://github.com/liusihang/GTA6LocalizationPlus-Translations)**, keeping transcripts, terminology, and language-pack builds separate from the player and recognition engine. You can contribute a single line, one song, one radio show, or a complete language.

- **Four categories:** radio/podcasts, music, NPC dialogue, and police radio.
- **Context-preserving worksheets:** TSV files grouped by episode, song, conversation, or audio track, with original text and a Simplified Chinese reference.
- **Reviewable PR workflow:** stable cue IDs, glossary references, and automated pull-request validation.
- **Versioned language packs:** accepted translations compile into SQLite subtitle databases and downloadable language bundles.

The [locale registry](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/config/locales.json) currently lists **10 target locales** open for community contributions: Simplified and Traditional Chinese, Latin American and general Spanish, Brazilian Portuguese, Japanese, Korean, French, German, and Russian. Registered locales do not necessarily have complete translations or published packs.

**[Explore the translation project](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** · [Contribution guide](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/CONTRIBUTING.md) · [Glossary](https://github.com/liusihang/GTA6LocalizationPlus-Translations/tree/main/glossary) · [Language-pack releases](https://github.com/liusihang/GTA6LocalizationPlus-Translations/releases)

### Contribute in four steps

1. **Pick a category:** download a [radio](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.radio.zip?raw=1), [music](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.music.zip?raw=1), [NPC](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.npc.zip?raw=1), or [police-radio](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/worksheets/translation-kit.police_unified.zip?raw=1) worksheet kit.
2. **Translate in context:** open `INDEX.tsv`, choose a grouped TSV, and fill `translation` only on rows marked `translate` (leave `context-only` rows untouched; partial translations are welcome).
3. **Open a pull request:** place the edited TSV under `submissions/<locale>/` in your fork without modifying source text, cue IDs, or revision fields.
4. **Review & build:** GitHub checks the submission automatically; merged translations are included in subsequent database builds and can be published as versioned language packs.

See [SPEC.md](https://github.com/liusihang/GTA6LocalizationPlus-Translations/blob/main/SPEC.md) for file rules, locale codes, and database compatibility details.

## How LocalizationPlus fits into Veyra

| Project | Role |
| --- | --- |
| **[Veyra](https://github.com/Likely7/Veyra-NRVideo)** | Host player providing video playback, capture, streaming, GPU enhancement, and rendering. |
| **[LocalizationPlus (this repo)](https://github.com/liusihang/Veyra-LocalizationPlus)** | Veyra enhancement module for audio recognition, game subtitles, lyrics, police HUD, and compatible player releases. |
| **[Global Translation Initiative](https://github.com/liusihang/GTA6LocalizationPlus-Translations)** | Community translation workspace for worksheets, terminology, review, and language packs. |

Because LocalizationPlus integrates directly into Veyra, this repository includes upstream Veyra code. For general installation, GPU features, and upstream releases, visit [Likely7/Veyra-NRVideo](https://github.com/Likely7/Veyra-NRVideo).

## Development, issues & safety

- **Docs:** [GameSub multi-resource architecture](scripts/gamesub/MULTI_RESOURCES.md) · [Runtime and subtitle integration](docs/RADIO_PODCAST_SUBTITLES.md) · [2.2.5 source integration notes](docs/GAMESUB_BASE_2.2.5.md)
- **Issues:** report recognition, installation, or HUD bugs in [LocalizationPlus issues](https://github.com/liusihang/Veyra-LocalizationPlus/issues); report translation or terminology feedback in [Translations issues](https://github.com/liusihang/GTA6LocalizationPlus-Translations/issues).
- **Safety:** download binaries only from the GitHub Releases linked above (or [Likely7's official Releases](https://github.com/Likely7/Veyra-NRVideo/releases) for upstream Veyra) and verify SHA-256 checksums before installing.
- **License & notices:** [GPL-3.0](LICENSE) · [NOTICE](NOTICE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)

LocalizationPlus is a community-developed enhancement module for Veyra. It is not affiliated with or endorsed by Rockstar Games or Take-Two Interactive. GTA and related marks belong to their respective owners.
