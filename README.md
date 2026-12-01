# Suzaku Shijuusou -"Saikyou" no Katana Hime- (朱雀四重奏 -"最強"ノ刀姫-) — English Translation Patch

Complete English translation patch, runtime engine hook, and UI localization toolkit for **朱雀四重奏 -"最強"ノ刀姫-** (*Suzaku Shijuusou -"Saikyou" no Katana Hime-*, CRYSTALiA / AMUSE CRAFT, 2025 — [VNDB v55293](https://vndb.org/v55293)).

> **Disclaimer**: This repository contains only English translation scripts, open-source fonts, and open-source build/hooking tools. No copyrighted original game assets are included. You must own a legal copy of the Japanese game to build and use this patch.

---

## Features

- **100% Script & BGM Translation**: All 22 script, UI, and BGM files (`2,591` story rows across 20 scenes + `26` UI/system strings + `46` `MUSIC.CSV` BGM tracks) translated into English with Japanese honorifics preserved (following the four Suzakuin sisters' cross-era address dynamics) and ruby/furigana removed, aligned against [VNDB v55293](https://vndb.org/v55293) and KATANA Project series canon (`v21465`, `v28712`, `v47880`).
- **Crash-Free Runtime Text Overlay (`version.dll` + `suzaku4_en.dat`)**:
  - Hooks `suzaku4.exe`'s single `TEXT.DAT` reader (`RVA 0x6e0b0`) to serve translated CP932 strings directly from `suzaku4_en.dat` (`SZK1` format, `4,630` entries).
  - Leaves original `data.pac`, `SCRIPT.SRC`, and `system.pac` 100% untouched—eliminating shifted-offset crashes, length limits, and save-file incompatibilities.
- **Calibrated Proportional Google Font Typography**:
  - Bundles OFL Google Fonts (`Barlow Semi Condensed Medium` default, plus `Fira Sans Condensed` and `Encode Sans Semi Condensed`).
  - Hooks `Pal.dll` delay-load (`CreateFontA`, `PalFontSetType`, `PalFontBegin`, `PalFontSetFontSize`, `PalFontGetSize`) **plus** Suzaku4's 2025 `PalFontDrawText` / `PalFontGetDrawTextRect` path to fix `Pal.dll`'s half-width threshold snapping wide glyphs (`m`, `W`) to full-width.
  - Live-verified at `DefaultSize=30`, `HeightScalePercent=97`, `wrap_width=805px` with zero descender clipping, localized English window title, and automatic `save\favoice.dat` quote sanitization.
- **Complete UI Localization (`dist/patch.pac` + `dist/csv.pac`)**:
  - Lossless Softpal PAC v2 (`PAC/AMUSE`) and PGD3 (`GE \x00`, `Pal.dll`-compliant non-overlapping LZSS) codecs.
  - Localizes **97 `system.pac` UI graphics** into a standalone `dist/patch.pac` (mounted via `ARCHIVE.DAT` with higher priority than `system.pac`): confirmation popups, common nav pills, System/Touch-Mode/Sound/Save/Load/Favorite Voice/Music Mode screens, glowing English Title Screen hover states, and post-clear Impressions Form popup.
  - Updates `csv.pac` with English-tuned `SYSTEM.INI` and comma/tag-safe translated `MUSIC.CSV`.

---

## Building from Source

### Prerequisites
- A legal copy of **朱雀四重奏 -"最強"ノ刀姫-** (`suzaku4.exe`, `data.pac`, `csv.pac`, `system.pac`).
- Python 3.10+ with `pillow` and `numpy` (`pip install pillow numpy`).
- Visual Studio (MSVC x86 toolset) to compile `hook/version.dll`.

### Build Steps
1. **Extract pristine metadata & original archives** (reads your game directory strictly read-only):
   ```powershell
   python tools/text_extract.py --game-dir "D:\Path\To\朱雀四重奏-最強の刀姫-" --workspace .
   ```
2. **Compile the x86 proxy hook** (`hook/version.dll`):
   ```powershell
   cmd /c hook\build.bat
   ```
3. **Render all 97 localized UI `.PGD` assets** (update `GAME_DIR` in `tools/render_ui.py` if your game path differs):
   ```powershell
   python tools/render_ui.py
   ```
4. **Run QA lint & assemble `dist/`**:
   ```powershell
   python tools/qa_lint.py
   python tools/build_patch.py --strict-complete
   ```

---

## Installing the Built Patch

1. In your **朱雀四重奏-最強の刀姫-** installation folder, **back up `csv.pac`**. Keep your original `data.pac` and `system.pac` untouched.
2. Copy everything inside `dist/` (`version.dll`, `suzaku4_en.ini`, `suzaku4_en.dat`, `csv.pac`, `patch.pac`, and `en_fonts/`) into the game folder, overwriting `csv.pac`.
3. Launch `suzaku4.exe` normally.

### Changing the Font
Edit `suzaku4_en.ini` next to `suzaku4.exe` to switch between the bundled Google Fonts (`Barlow Semi Condensed Medium`, `Fira Sans Condensed`, `Encode Sans Semi Condensed`) or adjust `DefaultSize` / `CharSpacingDelta` / `SpaceWidthPercent`.

---

## Repository Layout

| Path | Description |
|---|---|
| `tools/softpal_pac.py` | Softpal PAC v2 (`PAC/AMUSE`) unpacker/repacker with byte-exact SHA-256 roundtrip and `$`-table cipher |
| `tools/softpal_pgd.py` | Softpal PGD3 (`GE \x00`, method 3) lossless decoder & `Pal.dll`-compliant non-overlapping LZSS encoder |
| `tools/text_extract.py` | Extracts `TEXT.DAT` & `MUSIC.CSV` into 22 GalTransl JSONs + offset manifest |
| `tools/text_inject.py` | Compiles translated JSONs into `suzaku4_en.dat` (`SZK1`) with Windows GDI pixel word-wrapping |
| `tools/qa_lint.py` | Strict QA linter validating tags, CP932 encodability, and 3-line wrap budget across all 22 JSONs |
| `tools/render_ui.py` | Renders 97 localized `system.pac` UI `.PGD` graphics for `patch.pac` |
| `tools/build_patch.py` | End-to-end builder assembling `dist/` (`suzaku4_en.dat`, `csv.pac`, `patch.pac`, `version.dll`, `suzaku4_en.ini`, `en_fonts/`) |
| `tools/extract_glossary.py`, `tools/build_glossary.py` | Glossary extraction & VNDB v55293 + KATANA series term builder |
| `hook/` | x86 `version.dll` C++ proxy hook (`version_proxy.cpp`, `version.def`, `build.bat`, `suzaku4_en.ini`) |
| `assets/fonts/` | Bundled OFL Google Fonts TTFs |
| `work/gt_output/` | Complete translated & QA-polished GalTransl JSONs (22 files) |
| `work/glossary/` | VNDB-referenced character/term glossary & style guide |
| `work/reports/` | QA lint, build, and translation state reports |
