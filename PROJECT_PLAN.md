# English Translation Project Plan — 朱雀四重奏 -"最強"ノ刀姫- (*Suzaku Shijuusou -"Saikyou" no Katana Hime-*)

- **Title (JP)**: 朱雀四重奏 -"最強"ノ刀姫-
- **Title (EN / VNDB)**: *Suzaku Shijuusou -"Saikyou" no Katana Hime-* ([VNDB v55293](https://vndb.org/v55293))
- **Developer / Release**: CRYSTALiA / AMUSE CRAFT (2025-05-30, included in *-KATANA Project CompleteBox- Kōka Kenran*)
- **Source Game Directory (Read-Only)**: `d:\Video_Game\Visual Novel\CRYSTALiA\CRYSTALiA\朱雀四重奏-最強の刀姫-`
- **Workspace**: `d:\Documents\Suzaku4`
- **Reference Blueprint**: `d:\Documents\yureaka_en` (*Akatsuki Yureru Koi Akari*, VNDB v28712)

---

## 1. Engine Comparison: Yureaka (2020) vs. Suzaku4 (2025)

All binary, archive, codec, and layout findings below were directly verified against `suzaku4.exe` and its `.pac` archives (strictly read-only):

| Component | *Akatsuki Yureru Koi Akari* (`yureaka_en`) | *Suzaku Shijuusou* (`Suzaku4`) | Impact on Porting |
|---|---|---|---|
| **Executable** | x86 `yureaka.exe` + `dll/Pal.dll` | x86 `suzaku4.exe` (`1,090,048 B`, PE x86 `0x014C`) + `dll/Pal.dll` (`1,258,496 B`) | **Identical architecture** (`\dll\PAL.dll` delay-load) |
| **Archive Format** | Softpal PAC v2 (`PAC/AMUSE`) + `$`-table cipher | Softpal PAC v2 (`PAC/AMUSE`) + identical `$`-table XOR key (`0xF7D5859D`) | **100% compatible** — `data.pac` (141 entries, 5 encrypted tables) & `csv.pac` (17 entries) verified **byte-exact roundtrip** |
| **Script Format** | `data.pac/SCRIPT.SRC` (`Sv20`) + `TEXT.DAT` (`$TEXT_LIST__`) | `data.pac/SCRIPT.SRC` (`Sv20`) + `TEXT.DAT` (`$TEXT_LIST__`) | **100% compatible** — `TEXT.DAT` decrypt/parse/rebuild/encrypt verified **byte-exact** |
| **`TEXT.DAT` Reader Hook RVA** | `RVA 0x589f0` (`55 8b ec 56 8b 75 08`, `ecx=dst, edx=obj, [esp+4]=off, [esp+8]=max_len`, plain `ret`) | **`RVA 0x6e0b0`** (`0x0046e0b0`) — **bit-for-bit identical prologue, calling convention, and `0x10000000`/`0x0fffffff` checks** | **1-line constant change** in `hook/version_proxy.cpp` (`0x589f0` → `0x6e0b0`) |
| **Text Scale** | `48,456` `TEXT.DAT` entries (`27,974` story/UI/BGM rows across 137 JSONs) | **`5,842`** `TEXT.DAT` entries (`2,591` story records across **20 scenes**, **`69,520` JP chars**, 19 speakers + 24 UI/system strings) | **~1/9th the script size** (~2h VN length per VNDB) — fast end-to-end execution |
| **Scene Markers** | `^紅月.*_\d+` (IDs `1031..48453`) | `^四姉妹SP本文_\d+` (`四姉妹SP本文_01` .. `四姉妹SP本文_16`, incl. `13_1`–`13_5`, IDs `1203..5827`) | Update marker regex & story ID bounds in `tools/text_extract.py` |
| **UI Tooltip IDs** | `TEXT.DAT[179..197]`, `318`, `328/333/335`, `541`, `690` | `TEXT.DAT[200..219]` (adds `219: サウンド設定` "Sound Settings"), `350`, `360/365/367`, `587`, `760` | Remap audited UI ID table in `tools/text_extract.py` |
| **BGM Track Titles** | Stored in `TEXT.DAT[5..38]` (34 tracks) | Stored in **`csv.pac/MUSIC.CSV`** (46 tracks, column 4) | Export `001_bgm_titles.json` from `MUSIC.CSV` & patch `MUSIC.CSV` inside `dist/csv.pac` |
| **TIPS System** | Active (`107` TIPS entries, `210` PGD cards in `tips.pac` + `TIPS.CSV` + `<dNNNN>` links) | **Disabled (`TIPS_FLAG = 0`)**; dummy 1-line `TIPS.CSV`, no `tips.pac`, 0 story `<dNNNN>` links | **Major time saver**: skip `render_tips.py` and `TIPS.CSV` patching entirely |
| **Inline Story Tags** | `<r>`, `<dNNNN>`, `<sN>`, `<center>`, `<c#...>` | Only `<r>` (93 pairs, dropped), `<br>` (930, rejoined), and **`<s36>`/`<s32>`** (5 lines total: IDs 1263, 1267, 1866, 2197, 2541) | Minimal tag surface (note ID 1866 has `</s>」` ordering — handle cleanly in QA linter) |
| **Textbox Geometry (`SYSTEM.INI`)** | `1280×720`, `FONT_SIZE=26`, `DEF_FONT_TYPE=4`, `TEXT_DRAW_X=280`, `Y=587`, `W=790`, `H=120` | **Identical** (`1280×720`, `FONT_SIZE=26`, `DEF_FONT_TYPE=4`, `TEXT_DRAW_X=280`, `Y=587`, `W=790`, `H=120`) | Reuse Yureaka's exact proven English layout (`DefaultSize=28`, `TEXT_DRAW_X=260`, `Y=576`, `W=830`, `H=136`, `wrap_width=795px`) |
| **Window Title** | `紅月...` (`0x8D 0x67 0x8C 0x8E`) | `SYSTEM.INI` `PRODUCT_NAME = "朱雀四重奏-最強の刀姫-"` (`朱雀` = `0x8E 0xE9 0x90 0x9D`) | Update `looks_like_game_title()` prefix bytes in `version_proxy.cpp` & `suzaku4_en.ini` |
| **UI Graphics Override (`patch.pac`)** | `patch.pac` existed (`1` CG + `321` overrides) | No original `patch.pac`, **but `data.pac/ARCHIVE.DAT` explicitly mounts `patch` after `system`/`battle`!** | Creating a fresh `dist/patch.pac` overrides `system.pac` UI `.PGD`s cleanly without modifying original `system.pac` (`46 MB`) |
| **UI `.PGD` Assets (`system.pac`)** | `PGD3` (`GE \x00`), 111 localized assets | `PGD3` (`GE \x00`), **485 entries**; **78 of 82** Yureaka localized `.PGD` filenames exist identically in `suzaku4`'s `system.pac` (missing only TIPS/Special/Unlock/Lock) and decode/re-encode **100% lossless** with `softpal_pgd.py` | Directly adapt `render_ui.py` for Suzaku4's theme & character tabs (4 Suzakuin sisters + Mikoto + Other) |

---

## 2. Proven Architectural Lessons Carried Over from `yureaka_en`

1. **Zero-Mutation Runtime Overlay (`version.dll` + `suzaku4_en.dat`)**:
   - Never repack `data.pac` or modify `SCRIPT.SRC` offsets. Instead, hook `suzaku4.exe` at **`RVA 0x6e0b0`** and serve translated CP932 strings from a binary-searched overlay (`SZK1` format, identical to `YUR1`) keyed by original `TEXT.DAT` absolute byte offset.
   - Guarantees zero offset-shift crashes, zero string-length limits, and 100% save-file compatibility.
2. **Proportional Google Font Typography (`Pal.dll` Delay-Load Hooks)**:
   - Register OFL Google Fonts (`Barlow Semi Condensed Medium` default, plus `Fira Sans Condensed` and `Encode Sans Semi Condensed`) via `AddFontResourceExA(..., FR_PRIVATE, 0)`.
   - Intercept `LoadLibraryA/ExA` + `GetProcAddress` on `\dll\PAL.dll` to force `PalFontSetType(4 -> 2)` (GDI proportional instead of Softpal bitmap font), patch `Pal.dll!CreateFontA` (`nWidth=0`, `HeightScalePercent=104`, `DEFAULT_CHARSET`, `ANTIALIASED_QUALITY`), and adjust `PalFontGetSize` (`CharSpacingDelta=-2`, `SpaceWidthPercent=26`).
   - Pre-wrap English dialogue with Windows GDI `GetGlyphOutlineA` pixel metrics (`795px` wrap width, `<= 3` lines per box) during `text_inject.py`.
3. **Favorite Voice CSV Crash Guard (`save\favoice.dat`)**:
   - Keep `yureaka_en`'s `sanitize_favoice_dat()` routine in `version_proxy.cpp` AND use pure ASCII quotes/punctuation so saving a Favorite Voice line never nests unescaped `"` inside Softpal's 5th CSV field and crashes on next boot.
4. **Non-Overlapping `Pal.dll`-Compliant LZSS for `.PGD` UI Graphics**:
   - Reuse `softpal_pgd.py`'s exact `Pal.dll`-compliant PGD3 encoder (`overlaps=0`, `min_dist=5`, `max_long=1027`) so localized `patch.pac` graphics never trigger Softpal's overlapping-copy decompressor bug.

---

## 3. Workspace Layout (`d:\Documents\Suzaku4\`)

```text
d:\Documents\Suzaku4\
├── PROJECT_PLAN.md                 # This plan
├── assets/
│   └── fonts/                      # Copy OFL Google Fonts from yureaka_en/assets/fonts/
├── hook/
│   ├── version_proxy.cpp           # Adapted x86 proxy hook (RVA 0x6e0b0, SZK1, suzaku4_en.ini, 朱雀 title)
│   ├── version.def                 # 17 version.dll export forwarders
│   ├── build.bat                   # MSVC x86 build script
│   └── suzaku4_en.ini              # User-configurable font & hook settings
├── tools/
│   ├── softpal_pac.py              # [DONE] Byte-exact PAC v2 + $-table codec
│   ├── softpal_pgd.py              # Port from yureaka_en (lossless PGD3 codec)
│   ├── extract_glossary.py         # [DONE] Game + VNDB v55293 raw candidate extractor
│   ├── build_glossary.py           # [DONE] Canonical terms.json, glossary_galtransl.txt, style_guide.md
│   ├── text_extract.py             # Extract 20 story scenes + 000_ui_system.json + 001_bgm_titles.json
│   ├── text_inject.py              # Compile suzaku4_en.dat (SZK1) with GDI pixel word-wrapping
│   ├── qa_lint.py                  # Strict QA linter (counts, tags, CP932, 3-line overflow, quotes, JP residue)
│   ├── render_ui.py                # Localize ~78–90 system.pac UI .PGD graphics into work/pgd_overrides/
│   └── build_patch.py              # Assemble dist/ (version.dll, suzaku4_en.ini, suzaku4_en.dat, csv.pac, patch.pac, en_fonts/)
├── work/
│   ├── original/                   # Pristine read-only cached backups (data.pac, csv.pac, TEXT.DAT.dec, SYSTEM.INI, MUSIC.CSV)
│   ├── metadata/                   # manifest.json (1:1 text_id / abs_offset / speaker / scene mapping)
│   ├── glossary/                   # [DONE] vndb_v55293.json, glossary_raw_candidates.json, terms.json, glossary_galtransl.txt, style_guide.md
│   ├── gt_input/                   # 22 GalTransl UTF-8 JSONs (000_ui_system, 001_bgm_titles, 002..021 四姉妹SP本文_01..16)
│   ├── gt_output/                  # Translated English JSONs (1:1 filenames)
│   ├── pgd_overrides/              # Rendered localized UI .PGD files for patch.pac
│   └── reports/                    # extraction-summary.json, qa-lint-report.json, build-report.json, translation-state.md
└── dist/                           # Final drop-in English patch folder
```

---

## 4. Phased Execution Roadmap

### Phase 0 — Glossary & Reference Alignment ✅ (Completed)
- Cached VNDB v55293 + KATANA series character references (`v21465`, `v23744`, `v28537`, `v28712`, `v47880`) in `work/glossary/vndb_v55293.json`.
- Extracted all 19 speakers, 64 unique ruby pairs, quoted lore terms, and 46 `MUSIC.CSV` tracks directly from the read-only game archives into `work/glossary/glossary_raw_candidates.json`.
- Built curated `work/glossary/terms.json`, `work/glossary/glossary_galtransl.txt`, and `work/glossary/style_guide.md` (including the 4-sister cross-era honorific matrix and full continuity with `yureaka_en`).

### Phase 1 — Extraction & Pipeline Porting
1. Port `tools/softpal_pgd.py`, `tools/text_extract.py`, `tools/text_inject.py`, `tools/qa_lint.py`, and `tools/build_patch.py` from `yureaka_en`, adapting:
   - `STORY_START_ID = 1203`, `STORY_END_ID = 5827`, `SCENE_MARKER_RE = ^四姉妹SP本文_\d+`
   - Audited `UI_TRANSLATABLE_IDS` (`200..219`, `350`, `360/365/367`, `587`, `760`)
   - `001_bgm_titles.json` sourced from `csv.pac/MUSIC.CSV` (46 tracks) and repacked into `dist/csv.pac`
   - Overlay magic `SZK1` (`suzaku4_en.dat`)
2. Run `tools/text_extract.py` to export all **22 JSON files** (`2,591` story rows + `24` UI rows + `46` BGM titles = `2,661` total rows) and verify byte-exact `TEXT.DAT` + `data.pac` + `csv.pac` roundtrip.
3. Copy OFL fonts from `d:\Documents\yureaka_en\assets\fonts\` to `d:\Documents\Suzaku4\assets\fonts\`.

### Phase 2 — Engine Hook Build & Smoke Test (Early Live Verification!)
1. Port `hook/version_proxy.cpp`, `hook/version.def`, `hook/build.bat`, and `hook/suzaku4_en.ini`:
   - Detour `TEXT.DAT` reader at **`RVA 0x6e0b0`** (verify prologue `55 8b ec 56 8b 75 08`)
   - Overlay magic `SZK1`, file `suzaku4_en.dat`, config `suzaku4_en.ini`, log `suzaku4_en.log`
   - Window title prefix match `朱雀` (`0x8E 0xE9 0x90 0x9D`) → `"Suzaku Shijuusou -\"Saikyou\" no Katana Hime-"`
2. Compile x86 `hook/version.dll` via MSVC x86 toolset (`cmd /c hook\build.bat`).
3. **Smoke-test build (`dist_smoke/`)**: translate only `000_ui_system.json`, `001_bgm_titles.json`, and the opening scene `002_四姉妹SP本文_01.json` (10 lines) + `003_四姉妹SP本文_02.json` (96 lines). Build `dist_smoke/` and verify in-game:
   - Detour triggers cleanly (`[Detour] RVA 0x6e0b0 TEXT.DAT overlay detour installed OK` in `suzaku4_en.log`)
   - English proportional font renders cleanly with zero clipping in dialogue box, backlog, and Favorite Voice
   - `patch.pac` (with 1 test UI graphic) overrides `system.pac` as expected per `ARCHIVE.DAT`
   - `MUSIC.CSV` English BGM titles display cleanly in Music Mode

### Phase 3 — Full Script Translation (`2,591` Story Rows / 20 Scenes)
- Translate all 20 story JSONs (`002_四姉妹SP本文_01.json` through `021_四姉妹SP本文_16.json`, `69,520` JP chars total — ~9× smaller than *Yureaka*) plus `000_ui_system.json` and `001_bgm_titles.json` using `work/glossary/glossary_galtransl.txt` and `work/glossary/style_guide.md`.
- Maintain strict continuity with:
  - **Sister honorific matrix** (Momiji bare names; Nadeshiko `Momiji-oneechan` / `Miyako-chan` / `Tsubaki-chan`; Miyako bare names + rare `-neesan`; Tsubaki `-neesan` / finale `Miyako-oneechan`).
  - **Battle callouts & sword arts** (`Shingan no Kiwamete`, `Suzaku Enbu`, `Garou Shikku`, `Akebasami`, `Zan-Rei-Ken`, `Aizen Myououken`, `Mumyoudou`, `Rigen Isshin-ryuu`, `Tengen Saimei-ryuu`).
  - **Box length budget** (`<= 240` chars / `<= 3` lines) and verbatim `<s36>`/`<s32>` tags on the 5 tagged lines.

### Phase 4 — Automated QA Lint & Typography Verification
- Run `python tools/qa_lint.py` across all 22 JSONs to enforce **0 errors, 0 warnings**:
  - 1:1 file count, record count, speaker-slot alignment, and valid English speaker names (all 19 speakers mapped)
  - 0 leftover Japanese characters, 0 unbalanced quotes, 0 malformed `<s36>`/`<s32>` tags
  - 100% CP932 encodability & pure ASCII quotes (safe for all Windows locales and `favoice.dat`)
  - 0 four-line pixel-wrap overflows at `795px` wrap width (`Barlow Semi Condensed Medium`, `28px`)

### Phase 5 — UI Graphics Localization (`dist/patch.pac`)
1. Audit all text-bearing `.PGD` assets in `system.pac` (start from the 78 verified matching filenames from `yureaka_en/tools/render_ui.py`: popups, common nav pills, System/Sound/Save/Load/Favorite Voice/Music Mode screens, Title screen buttons, and character voice tabs for the 4 Suzakuin sisters + Mikoto + Other).
2. Adapt `tools/render_ui.py` to generate localized `.PGD`s into `work/pgd_overrides/` and contact sheets into `work/ui_preview/` for visual inspection.
3. Verify every generated `.PGD` is lossless and `Pal.dll`-compliant (`overlaps=0`, `min_dist=5`, `max_long=1027`), then pack into `dist/patch.pac`.

### Phase 6 — Final Assembly & In-Game Acceptance Testing
1. Run `python tools/build_patch.py --strict-complete` to produce `dist/`:
   - `version.dll` (x86 proxy hook)
   - `suzaku4_en.ini` (`Log=0`)
   - `suzaku4_en.dat` (`SZK1` runtime text overlay)
   - `csv.pac` (English-tuned `SYSTEM.INI` + translated `MUSIC.CSV`)
   - `patch.pac` (localized UI `.PGD`s)
   - `en_fonts/` (bundled OFL Google Fonts)
2. Back up original `csv.pac` in game directory (original `data.pac` and `system.pac` remain untouched), install `dist/`, and smoke-check: Title Screen → Opening (`01`/`02`) → Battle scene (`13_1`–`13_5`) → Climax/Ending (`14`–`16`) → Save/Load → Backlog → Favorite Voice → System/Sound/Music Mode.

---

## 5. Risk Register & Mitigations

| Risk | Likelihood | Mitigation |
|---|---|---|
| **`patch.pac` not loaded automatically** (since game shipped without one) | Low (`ARCHIVE.DAT` lists `patch` explicitly) | Verify with 1 test `.PGD` in Phase 2 smoke test; fallback is repacking `system.pac` directly with `repack_pac2_with_overrides`. |
| **`Pal.dll` subtle difference vs. Yureaka** (`1,258,496 B`) | Low–Medium | Enable `Log=1` in Phase 2 smoke test to confirm all 4 `PalFont*` hooks + `CreateFontA` IAT patch fire cleanly; check `PalFontGetSize` glyph spacing visually. |
| **Title screen button dimensions / extra clear-state buttons** (`TITLE_FORM.CSV` has `title_btn_form` + `title_btn_kabegami`) | Medium | Read `TITLE_FORM.CSV` coordinates directly in `render_ui.py`; verify sprite sheet slices (`346×244`, 4 states × `61px`) before rendering. |
| **Line 1866 tag placement** (`<s36>「ええええ...！？</s>」`) | Known | Preserve exact tag balance in `qa_lint.py` and verify rendering in-game. |
| **Non-JP Windows locale / `favoice.dat` crash** | Mitigated | Keep pure ASCII punctuation + `sanitize_favoice_dat()` + `DEFAULT_CHARSET` in `version_proxy.cpp`. |
