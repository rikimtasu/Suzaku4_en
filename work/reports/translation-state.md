# Translation State — 朱雀四重奏 -"最強"ノ刀姫- (*Suzaku Shijuusou -"Saikyou" no Katana Hime-*)

**Status**: Complete Release Patch Built in [`d:\Documents\Suzaku4\dist\`](file:///d:/Documents/Suzaku4/dist/) — Phases 0–5 Complete (100% Script + 100% Active UI `.PGD` Graphics + x86 Proportional Hook, Ready for Final In-Game Verification)

| Item | Details |
|---|---|
| **Engine** | SOFTPAL / AMUSE CRAFT (x86 `suzaku4.exe` + `dll/Pal.dll`, PAC v2 `PAC/AMUSE`, PGD3 `GE \x00`, runtime `SZK1` overlay on `RVA 0x6e0b0`, `PalFontDrawText`/`PalFontGetDrawTextRect` kerning hook) |
| **Script Coverage** | **100.00%** — all **22** JSONs (`2,663` rows: `26` UI + `46` `MUSIC.CSV` BGM titles + `2,591` story rows across all 20 scenes `四姉妹SP本文_01`–`16`). Post-review & polish verified **0 QA errors, 0 warnings, 0 four-line overflows, 0 leftover JP, 0 non-ASCII, 0 unbalanced quotes, 0 missing terminal punctuation, 0 speaker mismatches**. |
| **Runtime Overlay** | `dist/suzaku4_en.dat` (`273,847 B`, **4,630** `SZK1` entries: `2,616` messages + `2,014` speaker names, SHA-256 `921aa2314910138c57f19da34ca94e1eb02228b8f36fe32550bd6374d9a492f0`; encodes story `%` as CP932 `0x81 0x93` to bypass Softpal's `FONT_EX` `%` heart-icon escape). Original `data.pac` stays untouched. |
| **Config & Music CSV** | `dist/csv.pac` (`34,507 B`, 17 entries, SHA-256 `0ec92e2822418acfe43938371a778e05d37063293a4995da7de2e6950ececde4`) with live-verified `SYSTEM.INI` (`DefaultSize=30`, `HeightScalePercent=97`, `TEXT_DRAW_X=256`, `TEXT_DRAW_Y=576`, `TEXT_DRAW_WIDTH=840`) and all 46 comma/tag-safe English `MUSIC.CSV` track titles. |
| **UI Graphics Patch** | `dist/patch.pac` (`3,918,363 B`, **97** localized PGD3 `.PGD` files, SHA-256 `f86d159f9b892ad9a8c2968cd7d9394c2f74879ddfd847c1e85342fbcb6a07b2`) mounted via `data.pac/ARCHIVE.DAT` (`patch` after `system`/`battle`). Covers Popups (4), Common Navigation (14), System + Touch Mode + Toggles + Shortcuts (31), Sound + Character Units (7), Save/Load (10), Favorites + BGM Player (18), and Title Screen + Impressions Form (13). Verified 97/97 exact dimension/mode/metadata parity with `system.pac` and 100% `Pal.dll` LZSS compliance (`835,971` backrefs, `0` overlaps, `min_dist=5`, `max_count=1027`). |
| **Hook & Fonts** | `dist/version.dll` (`145,408 B`, PE32 x86, `RVA 0x6e0b0` detour + `PalFontDrawText`/`PalFontGetDrawTextRect` proportional kerning + `0x81 0x93 -> %` glyph mapper + `favoice.dat` sanitizer), `dist/suzaku4_en.ini` (`1,855 B`, `Log=0`, `DefaultSize=30`, `HeightScalePercent=97`), `dist/en_fonts/` (4 bundled OFL Google Fonts). |
| **Verification** | Automated build & readback gates 100% passed (`qa_lint.py` 0 errors / 0 warnings, `build_patch.py --strict-complete` clean, `patch.pac` + `csv.pac` + `suzaku4_en.dat` + `version.dll` verified). Ready for final user in-game UI & playthrough verification. |

## Release Package (`dist/`)

Copy everything from `d:\Documents\Suzaku4\dist\` into your game directory (back up your original `csv.pac` first):

- `version.dll` (`145,408 B`) — x86 runtime hook & proportional font kerning fix
- `suzaku4_en.ini` (`1,855 B`) — locked font & typography settings (`Log=0`, `DefaultSize=30`, `HeightScalePercent=97`)
- `suzaku4_en.dat` (`273,847 B`) — full English script + speaker overlay (`4,630` entries)
- `csv.pac` (`34,507 B`) — patched `SYSTEM.INI` + 46 localized `MUSIC.CSV` track titles
- `patch.pac` (`3,918,363 B`) — 97 localized UI `.PGD` graphics overriding `system.pac`
- `en_fonts\` — 4 bundled OFL Google Fonts (`BarlowSemiCondensed-Medium.ttf`, `EncodeSansSemiCondensed-Medium.ttf`, `FiraSansCondensed-Medium.ttf`, `FiraSansCondensed-Regular.ttf`)
