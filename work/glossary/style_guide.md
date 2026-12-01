# Translation Style Guide — 朱雀四重奏 -"最強"ノ刀姫- (*Suzaku Shijuusou -"Saikyou" no Katana Hime-*)

## 1. Core Rules & Series Continuity
- **Reference**: Follow [VNDB v55293](https://vndb.org/v55293) and KATANA Project series canon (`v21465` *Kizuna Kirameku Koi Iroha*, `v28712` *Akatsuki Yureru Koi Akari*, `v47880` *Setsuna ni Kakeru Koi Hanabi*) as recorded in `terms.json` / `glossary_galtransl.txt`.
- **Natural, idiomatic English** preserving sisterly banter, comedic timing, and high-stakes sword-fighting intensity.
- **Honorifics — KEEP**: Retain Japanese honorifics (`-san`, `-kun`, `-chan`, `-sama`, `-sensei`, `-neesan`, `-oneechan`, `Onee-chan`, `Ojou-sama`, `Ojii-sama`) naturally in English.
- **Ruby / Furigana — DROP**: All 93 `<r...>...</r>` tags in `TEXT.DAT` are stripped during extraction. Do **not** add parenthetical Japanese readings in prose.

## 2. Crucial Sister Birth Order & Cross-Era Honorific Matrix
Because *Enmi's Insect Jar* warps time (`《刻》`), the four Suzakuin sisters are pulled from **different eras** (making the younger sisters Tsubaki & Miyako physically older than Momiji & Nadeshiko!). Preserve their exact address conventions:

| Speaker | Birth Order | Era | How She Addresses the Other Sisters |
|---|---|---|---|
| **Momiji** (紅葉) | 1st (Eldest) | *Yureaka* | `Nadeshiko`, `Miyako`, `Tsubaki` (bare given names; occasionally `Tsubaki-chan`) |
| **Nadeshiko** (撫子) | 2nd | *Setsuna* | `Momiji-oneechan` (`紅葉お姉ちゃん`), `Miyako-chan` (`都子ちゃん`), `Tsubaki-chan` (`椿ちゃん`) |
| **Miyako** (都子) | 3rd | *Kizuna* | `Momiji`, `Nadeshiko`, `Tsubaki` (bare given names; occasionally `Momiji-neesan` / `Nadeshiko-neesan` when bowing to birth order) |
| **Tsubaki** (椿) | 4th (Youngest) | *Kizuna* | `Momiji-neesan` (`紅葉姉さん`), `Nadeshiko-neesan` (`撫子姉さん`), `Miyako-neesan` (`都子姉さん`; affectionate `Miyako-oneechan` in finale) |

- When Momiji/Nadeshiko tease Tsubaki about being older here (`椿お姉ちゃん`), keep it as `Tsubaki-oneechan`!
- Keep `Sasaki-sensei` (`佐々木先生`), `Iori-sensei` (`伊織先生`), `Touki-kun` (`刀輝くん`), `Saya-chan` (`桜夜ちゃん`), `Sia-chan` (`シアちゃん`), `Kazuma-san` (`一馬さん`), `Freesia-sama` (`フリージア様`), `Ojii-sama` (`お爺様`).

## 3. Mandatory Engine Tag & Format Preservation
- Keep the **exact JSON array length**, **record order**, and `"name"` keys of every file in `gt_input/`.
- **Preserve all inline engine tags verbatim**:
  - `<s36>...</s36>` / `<s32>...</s32>` — font size overrides (5 lines total in `TEXT.DAT`: IDs 1263, 1267, 1866, 2197, 2541; note ID 1866 has `</s>` before the closing quote `」` in JP — keep closing `</s>` cleanly matched).
  - No `<dNNNN>` TIPS links or `<center>` tags exist in story text (`TIPS_FLAG = 0`).
- **Line Wrapping**: Do **not** manually insert `<br>` in normal story dialogue — `tools/text_inject.py` pixel-wraps English automatically using `Barlow Semi Condensed Medium` (`28px` / `795px` wrap width, identical `1280x720` geometry to *Yureaka*). Preserve `<br>` only in UI tooltips (`000_ui_system.json`).
- **Box Length Budget**: Target **<= 240 English characters** per dialogue box (<= 3 lines × ~80 chars).
- **Dialogue Quotes & Punctuation**: Replace `「...」` with ASCII `"..."`, `（...）` with `(...)`, `『...』` with `'...'` or `"..."`. Use pure ASCII punctuation (`"`, `'`, `--`, `...`) so CP932 encoding and `save/favoice.dat` work cleanly on all Windows locales.
