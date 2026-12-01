#!/usr/bin/env python3
"""Generate curated canonical glossary files (`terms.json`, `glossary_galtransl.txt`, `style_guide.md`)
for 朱雀四重奏 -"最強"ノ刀姫- (Suzaku Shijuusou -"Saikyou" no Katana Hime-) combining:
- VNDB v55293 + KATANA Project series official character names (v21465, v23744, v28712, v47880)
- All 19 exact speaker-box labels from TEXT.DAT
- World-building, Jindou/Tenju lore, organizations, locations, sword styles, and techniques
  (aligned with yureaka_en canonical terminology for full series consistency)
- All 46 BGM track titles from csv.pac/MUSIC.CSV
"""
from __future__ import annotations

import json
import pathlib

WORKSPACE = pathlib.Path(r"d:\Documents\Suzaku4")
GLOSS_DIR = WORKSPACE / "work" / "glossary"

# 1. Official VNDB v55293 + KATANA Series Characters Present or Mentioned in Suzaku4
CHARACTERS = [
    # Four Suzakuin Sisters — Primary Cast (VNDB v55293)
    {"jp": "朱雀院紅葉", "en": "Suzakuin Momiji", "note": "Primary heroine (VNDB c91890), female, 1st/eldest Suzakuin sister (from Akatsuki Yureru Koi Akari era)"},
    {"jp": "紅葉", "en": "Momiji", "note": "Given name of Suzakuin Momiji (eldest sister; calls younger sisters without honorifics)"},
    {"jp": "朱雀院撫子", "en": "Suzakuin Nadeshiko", "note": "Primary heroine (VNDB c132292), female, 2nd Suzakuin sister, reigning Touji Gon-guuji (from Setsuna ni Kakeru Koi Hanabi era)"},
    {"jp": "撫子", "en": "Nadeshiko", "note": "Given name of Suzakuin Nadeshiko (2nd sister; calls Momiji 'Momiji-oneechan', Miyako/Tsubaki '-chan')"},
    {"jp": "朱雀院都子", "en": "Suzakuin Miyako", "note": "Primary heroine (VNDB c64321), female, 3rd Suzakuin sister, Freesia's maid (from Kizuna Kirameku Koi Iroha era)"},
    {"jp": "都子", "en": "Miyako", "note": "Given name of Suzakuin Miyako (3rd sister; physically older than Momiji/Nadeshiko in this cross-time story)"},
    {"jp": "朱雀院椿", "en": "Suzakuin Tsubaki", "note": "Primary heroine (VNDB c62574), female, 4th/youngest Suzakuin sister, Toujinegi (from Kizuna Kirameku Koi Iroha era)"},
    {"jp": "椿", "en": "Tsubaki", "note": "Given name of Suzakuin Tsubaki (youngest sister; calls all three older sisters '-neesan')"},
    {"jp": "朱雀院", "en": "Suzakuin", "note": "Surname of the Suzakuin family (Momiji, Nadeshiko, Miyako, Tsubaki, Masamori)"},

    # Supporting / Flashback / Cameo Speaking Characters
    {"jp": "佐々木巫琴", "en": "Sasaki Mikoto", "note": "Recurring series character (VNDB c65005), female, Murakumo Academy doctor"},
    {"jp": "佐々木", "en": "Sasaki", "note": "Surname of Sasaki Mikoto (often 'Sasaki-sensei')"},
    {"jp": "巫琴", "en": "Mikoto", "note": "Given name of Sasaki Mikoto (female)"},
    {"jp": "朱雀院柾盛", "en": "Suzakuin Masamori", "note": "The four sisters' grandfather (ruby: まさもり), retired master swordsman"},
    {"jp": "柾盛", "en": "Masamori", "note": "Given name of Suzakuin Masamori (male, sisters' grandfather)"},
    {"jp": "フリード", "en": "Freed", "note": "Male American underworld fighter in Miyako's US flashback (not Freesia)"},
    {"jp": "三城刀輝", "en": "Sanjou Touki", "note": "Kizuna Kirameku Koi Iroha protagonist (VNDB c63831), male; Tsubaki's love interest"},
    {"jp": "三城", "en": "Sanjou", "note": "Surname of Sanjou Touki"},
    {"jp": "刀輝", "en": "Touki", "note": "Given name of Sanjou Touki (male; called 'Touki-kun' by Tsubaki)"},
    {"jp": "上和泉桜夜", "en": "Kamiizumi Saya", "note": "Kizuna Kirameku Koi Iroha heroine (VNDB c62573), female"},
    {"jp": "上和泉", "en": "Kamiizumi", "note": "Surname of Kamiizumi Saya"},
    {"jp": "桜夜", "en": "Saya", "note": "Given name of Kamiizumi Saya (female; called 'Saya-chan' by Tsubaki)"},

    # Mentioned KATANA Series Characters (Cross-Title Continuity)
    {"jp": "フリージア・ゴッドスピード", "en": "Freesia Godspeed", "note": "Kizuna heroine (VNDB c62575), female, Miyako's mistress"},
    {"jp": "フリージア", "en": "Freesia", "note": "Given name of Freesia Godspeed (female)"},
    {"jp": "シアちゃん", "en": "Sia-chan", "note": "Tsubaki's affectionate nickname for Freesia Godspeed"},
    {"jp": "藍原しおん", "en": "Aihara Shion", "note": "Kizuna heroine (VNDB c62576), female"},
    {"jp": "しおん", "en": "Shion", "note": "Given name of Aihara Shion (female)"},
    {"jp": "カグヤ", "en": "Kaguya", "note": "Tsubaki Renka / Kizuna character (VNDB c76272), female"},
    {"jp": "ヨリシロくん", "en": "Yorishiro-kun", "note": "Murakumo Academy mascot/device (VNDB c65007)"},
    {"jp": "風嶺雪月花", "en": "Kazamine Setsugekka", "note": "Yureaka heroine (VNDB c91888), female; also appears as a shadow opponent"},
    {"jp": "風嶺", "en": "Kazamine", "note": "Surname of Kazamine family (Setsugekka, Keisetsu, Uino)"},
    {"jp": "雪月花", "en": "Setsugekka", "note": "Given name of Kazamine Setsugekka (female)"},
    {"jp": "風嶺蛍雪", "en": "Kazamine Keisetsu", "note": "Yureaka side character (VNDB c92310), female"},
    {"jp": "蛍雪", "en": "Keisetsu", "note": "Given name of Kazamine Keisetsu (female)"},
    {"jp": "村垣伊織", "en": "Muragaki Iori", "note": "Yureaka protagonist (VNDB c91892), male, homeroom teacher ('Iori-sensei')"},
    {"jp": "伊織", "en": "Iori", "note": "Given name of Muragaki Iori (male)"},
    {"jp": "九鬼旭", "en": "Kuki Asahi", "note": "Yureaka heroine / Setsuna side character (VNDB c91889), female, #2 Enbushi"},
    {"jp": "旭", "en": "Asahi", "note": "Given name of Kuki Asahi (female)"},
    {"jp": "滝川一馬", "en": "Takigawa Kazuma", "note": "Setsuna ni Kakeru Koi Hanabi protagonist (VNDB c132290), male; taught Nadeshiko Rigen Isshin-ryuu"},
    {"jp": "一馬", "en": "Kazuma", "note": "Given name of Takigawa Kazuma (male; called 'Kazuma-san' by Nadeshiko)"},
    {"jp": "風嶺初乃", "en": "Kazamine Uino", "note": "Setsuna side character (VNDB c132621), female; Nadeshiko's partner/manager"},
    {"jp": "初乃", "en": "Uino", "note": "Given name of Kazamine Uino (female)"},
    {"jp": "滝川小鞠", "en": "Takigawa Komari", "note": "Setsuna heroine (VNDB c132293), female (appears in engine tail table)"},
    {"jp": "小鞠", "en": "Komari", "note": "Given name of Takigawa Komari"},
    {"jp": "英パルヴィ", "en": "Hanabusa Palvi", "note": "Setsuna heroine (VNDB c132294), female (appears in engine tail table)"},
    {"jp": "パルヴィ", "en": "Palvi", "note": "Given name of Hanabusa Palvi"},
]

# 2. All 19 Exact Speaker-Box Labels in TEXT.DAT Story Range (1203..5827)
SPEAKER_NAMES = {
    "紅葉": "Momiji",
    "都子": "Miyako",
    "椿": "Tsubaki",
    "撫子": "Nadeshiko",
    "巫琴": "Mikoto",
    "黒い闇の男": "Man in Black Darkness",
    "フリード": "Freed",
    "ゆるい女の子": "Laid-Back Girl",
    "柾盛": "Masamori",
    "ふんわりした女の子": "Fluffy Girl",
    "謎の男": "Mysterious Man",
    "雪月花の影": "Shadow of Setsugekka",
    "？？？": "???",
    "ちっこい椿": "Little Tsubaki",
    "黒スーツの男": "Man in a Black Suit",
    "紅葉＆撫子": "Momiji & Nadeshiko",
    "桜夜": "Saya",
    "刀輝": "Touki",
    "椿＆撫子＆紅葉": "Tsubaki, Nadeshiko & Momiji",
}

# 3. World-Building, Organizations, Locations, Rituals, Sword Styles & Techniques
#    (Aligned with yureaka_en canonical glossary where overlapping!)
TERMS = [
    # Game Title & Core Plot
    {"jp": "朱雀四重奏", "en": "Suzaku Shijuusou", "cat": "title", "note": "VNDB v55293 main title ('Suzaku Quartet')"},
    {"jp": "朱雀四重奏 -\"最強\"ノ刀姫-", "en": "Suzaku Shijuusou -\"Saikyou\" no Katana Hime-", "cat": "title", "note": "Official VNDB v55293 full romaji title"},
    {"jp": "厭魅の蟲壺", "en": "Enmi's Insect Jar", "cat": "lore", "note": "Ruby: えんみのちゅうこ; forbidden Special-Grade Cursed Relic stolen from the Spirit Agency Vault (kodoku jar)"},
    {"jp": "神々の舞台", "en": "Stage of the Gods", "cat": "lore", "note": "Original ancient name of Enmi's Insect Jar"},
    {"jp": "特級呪物", "en": "Special-Grade Cursed Relic", "cat": "lore", "note": "Classification of Enmi's Insect Jar"},
    {"jp": "蟲毒", "en": "Kodoku", "cat": "lore", "note": "Ruby: こどく; survival-of-the-last-standing curse ritual"},
    {"jp": "異ノ道", "en": "Inomichi", "cat": "lore", "note": "Ruby: いのみち; spiritual barrier / otherworldly domain"},
    {"jp": "奉納演武", "en": "Sacred Martial Dedication", "cat": "lore", "note": "Ritual battle to determine the strongest blade user (origin of the Grand Dedication)"},
    {"jp": "呪術結界", "en": "Sorcery Barrier", "cat": "lore", "note": "Human-woven spiritual barrier created by the jar"},
    {"jp": "無明の闇", "en": "Darkness of Ignorance", "cat": "lore", "note": "Mumyou no Yami; primordial/causal darkness behind Keyou and Miyako's blade"},

    # Locations & Organizations (aligned with yureaka_en)
    {"jp": "叢雲学園", "en": "Murakumo Academy", "cat": "location", "note": "Jindou academy on Sumiyoshi Academic Island"},
    {"jp": "住吉学府", "en": "Sumiyoshi Academic Island", "cat": "location", "note": "5th sea-top special district / floating academic island"},
    {"jp": "篁組", "en": "Takamura Class", "cat": "organization", "note": "Ruby: たかむら; homeroom class at Murakumo Academy"},
    {"jp": "武芸科", "en": "Martial Arts Division", "cat": "organization", "note": "Combat track at Murakumo Academy"},
    {"jp": "叢雲演武祭", "en": "Murakumo Martial Festival", "cat": "event", "note": "Annual academy Jindou tournament (allows hand-to-hand combat)"},
    {"jp": "演武祭", "en": "Martial Festival", "cat": "event", "note": "Short for Murakumo Martial Festival"},
    {"jp": "大奉演", "en": "Grand Dedication", "cat": "event", "note": "Daihouen; professional Jindou tournament circuit (Setsuna era; hand-to-hand banned)"},
    {"jp": "大奉演番付", "en": "Grand Dedication Rankings", "cat": "event", "note": "Ranking ladder of professional Enbushi (Nadeshiko #1, Asahi #2)"},
    {"jp": "神所霊庁", "en": "Spirit Agency", "cat": "organization", "note": "Government supernatural bureau (keeps cursed relics in its Treasury/Vault)"},
    {"jp": "宝物殿", "en": "Treasury Vault", "cat": "location", "note": "Sealed vault of the Spirit Agency storing cursed relics"},
    {"jp": "佩刀護身会", "en": "Sword-Bearing Self-Defense Association", "cat": "organization", "note": "Aligned with yureaka_en"},
    {"jp": "朱雀院家", "en": "Suzakuin Family", "cat": "organization", "note": "Illustrious blade-wielding clan of the four sisters"},
    {"jp": "ＫＡＭＩＮＡＧＩ", "en": "KAMINAGI", "cat": "organization", "note": "Major Origami (Spirit-Type Mechanical Blade) manufacturer"},

    # Power System, Ranks & Lore (aligned with yureaka_en)
    {"jp": "刃道", "en": "Jindou", "cat": "lore", "note": "Way of the Blade competitive martial art"},
    {"jp": "刀仕禰宜", "en": "Toujinegi", "cat": "title", "note": "Champion title at Murakumo Academy"},
    {"jp": "刀仕権宮司", "en": "Touji Gon-guuji", "cat": "title", "note": "Top professional Jindou champion title (#1 in Grand Dedication; held by Nadeshiko)"},
    {"jp": "演武士", "en": "Enbushi", "cat": "role", "note": "Professional Jindou martial artist competing in the Grand Dedication"},
    {"jp": "退魔師", "en": "Exorcist", "cat": "role", "note": "Spirit Agency exorcist"},
    {"jp": "守人", "en": "Warden", "cat": "role", "note": "Ruby: もりびと; guardian assigned to the Spirit Agency Treasury Vault"},
    {"jp": "天呪", "en": "Tenju", "cat": "lore", "note": "Supernatural spirit arts/curses (controlled Keyou power)"},
    {"jp": "オリガミ", "en": "Origami", "cat": "lore", "note": "Spirit-Type Mechanical Blade (Katakana form of 折紙)"},
    {"jp": "霊式機巧刀", "en": "Spirit-Type Mechanical Blade", "cat": "lore", "note": "Formal name of Origami swords"},
    {"jp": "霊式機巧", "en": "Spirit-Type Mechanics", "cat": "lore", "note": "Spiritual-mechanical technology"},
    {"jp": "霊式具装", "en": "Spirit-Type Armament", "cat": "lore", "note": "Combat attire/equipment for Jindou"},
    {"jp": "バリアジャケット", "en": "Barrier Jacket", "cat": "lore", "note": "Protective Jindou energy armor"},
    {"jp": "霊刀", "en": "Spirit Blade", "cat": "lore", "note": "Reitou; sacred spirit katana (e.g., Suzakuin's Spirit Blade)"},
    {"jp": "戦人", "en": "Ikusabito", "cat": "lore", "note": "Ruby: いくさびと; ancient warrior / spirit fighter"},
    {"jp": "化妖", "en": "Keyou", "cat": "lore", "note": "Apparition / demonized spirit"},
    {"jp": "半妖", "en": "Hanyou", "cat": "lore", "note": "Half-apparition"},
    {"jp": "国津神", "en": "Kunitsukami", "cat": "lore", "note": "Earthly deities (Japanese mythology)"},
    {"jp": "天津神", "en": "Amatsukami", "cat": "lore", "note": "Heavenly deities (Japanese mythology)"},
    {"jp": "諸法無我", "en": "Shohou Muga", "cat": "lore", "note": "State of selflessness / Buddhist principle"},
    {"jp": "闘気の鎧", "en": "Armor of Fighting Spirit", "cat": "lore", "note": "《闘気の鎧》"},

    # Sword Styles & Techniques (from ruby tags & battle callouts)
    {"jp": "天元齊命流", "en": "Tengen Saimei-ryuu", "cat": "martial_art", "note": "Ruby: てんげんさいめいりゅう; sword style (aligned with yureaka_en)"},
    {"jp": "理元一辰流", "en": "Rigen Isshin-ryuu", "cat": "martial_art", "note": "Sword style of rationality ('Blade of Rationality') learned by Nadeshiko from Kazuma"},
    {"jp": "合理の剣", "en": "Blade of Rationality", "cat": "martial_art", "note": "Core philosophy of Rigen Isshin-ryuu"},
    {"jp": "雪月花流", "en": "Setsugekka-ryuu", "cat": "martial_art", "note": "Setsugekka's style (referenced with Kongouhou)"},
    {"jp": "神眼極手", "en": "Shingan no Kiwamete", "cat": "technique", "note": "Ruby: しんがんのきわめて; Momiji's predictive combat eye ('Shingan no Kiwamete, Start--!!')"},
    {"jp": "朱雀演舞", "en": "Suzaku Enbu", "cat": "technique", "note": "Ruby: すざくえんぶ; Tsubaki's secret ultimate art (秘選奥義)"},
    {"jp": "改二連・朱雀演舞", "en": "Kai-Niren: Suzaku Enbu", "cat": "technique", "note": "Modified Double-Chain Suzaku Enbu (climax combo)"},
    {"jp": "燕返し", "en": "Tsubame Gaeshi", "cat": "technique", "note": "Swallow Reversal (秘選)"},
    {"jp": "燕五連", "en": "Tsubame Goren", "cat": "technique", "note": "Fivefold Swallow Reversal (秘選)"},
    {"jp": "蘊奥神髄、朱鋏", "en": "Unnou Shinzui: Akebasami", "cat": "technique", "note": "Ruby: うんのうしんずい、あけばさみ; Momiji's scissor-blade ultimate"},
    {"jp": "朱鋏", "en": "Akebasami", "cat": "technique", "note": "Ruby: あけばさみ; Vermilion Shears"},
    {"jp": "餓狼疾駆", "en": "Garou Shikku", "cat": "technique", "note": "Ruby: がろうしっく; Nadeshiko's ultimate (Hungry Wolf Charge)"},
    {"jp": "心義・餓狼疾駆", "en": "Shingi: Garou Shikku", "cat": "technique", "note": "Heart-Technique: Garou Shikku (Nadeshiko)"},
    {"jp": "神華刀滅――斬・霊・剣", "en": "Shinka Toumetsu -- Zan-Rei-Ken", "cat": "technique", "note": "Ruby: ざんれいけん; Nadeshiko's spirit-cleaving strike"},
    {"jp": "斬・霊・剣", "en": "Zan-Rei-Ken", "cat": "technique", "note": "Ruby: ざんれいけん"},
    {"jp": "天地神命――愛染・明王剣", "en": "Tenchi Shinmei -- Aizen Myououken", "cat": "technique", "note": "Ruby: みょうおうけん; Nadeshiko's supreme Aizen Wisdom King Blade"},
    {"jp": "愛染・明王剣", "en": "Aizen Myououken", "cat": "technique", "note": "Ruby: みょうおうけん"},
    {"jp": "雷光剣", "en": "Raikouken", "cat": "technique", "note": "Ruby: らいこうけん; True Art (真技) Lightning Blade"},
    {"jp": "雷光・巌龍剣", "en": "Raikou Ganryuuken", "cat": "technique", "note": "Ruby: らいこうがんりゅうけん; True Art (真技) Lightning Ganryuu Blade"},
    {"jp": "我流・無明道", "en": "Garyuu: Mumyoudou", "cat": "technique", "note": "Ruby: むみょうどう; Miyako's self-styled Path of Ignorance"},
    {"jp": "天元齊命真伝・無明道", "en": "Tengen Saimei Shinden: Mumyoudou", "cat": "technique", "note": "Ruby: てんげんさいめい / むみょうどう; Miyako's climax finisher"},
    {"jp": "無明道", "en": "Mumyoudou", "cat": "technique", "note": "Ruby: むみょうどう"},
    {"jp": "表裏渾然・炎姫連斬", "en": "Hyouri Konzen: Enki Renzan", "cat": "technique", "note": "Suzakuin Secret Art (朱雀院奥義); twin-flame blade rush in climax"},
    {"jp": "金剛砲", "en": "Kongouhou", "cat": "technique", "note": "Ruby: こんごうほう; Vajra Cannon (aligned with yureaka_en)"},
    {"jp": "居合抜刀", "en": "Iai Quick-Draw", "cat": "technique", "note": "Iai battou"},
    {"jp": "二刀流", "en": "Dual-Wielding", "cat": "martial_art", "note": "Two-sword style (Tsubaki's trump card)"},
    {"jp": "一刀流", "en": "Single-Blade Style", "cat": "martial_art", "note": "One-sword style"},

    # Cultural / Comedy / Misc
    {"jp": "スザクハイパードラァイ", "en": "Suzaku Hyper Dry", "cat": "misc", "note": "Beer parody (Zero non-alcoholic version in opening; aligned with yureaka_en)"},
    {"jp": "鮭とば", "en": "Salmon Jerky", "cat": "misc", "note": "Sake-toba, Momiji's drinking snack"},
    {"jp": "発泡麦茶", "en": "Sparkling Barley Tea", "cat": "misc", "note": "Momiji's tongue-in-cheek euphemism for non-alcoholic beer"},
]


def main() -> int:
    GLOSS_DIR.mkdir(parents=True, exist_ok=True)
    raw = json.loads((GLOSS_DIR / "glossary_raw_candidates.json").read_text(encoding="utf-8"))

    terms_doc = {
        "schema": "suzaku4-en-glossary/1",
        "reference": "https://vndb.org/v55293",
        "series_references": [
            "https://vndb.org/v21465",
            "https://vndb.org/v23744",
            "https://vndb.org/v28712",
            "https://vndb.org/v47880",
        ],
        "title_jp": "朱雀四重奏 -\"最強\"ノ刀姫-",
        "title_en": "Suzaku Shijuusou -\"Saikyou\" no Katana Hime-",
        "conventions": {
            "honorifics": "keep",
            "ruby": "drop",
            "name_order": "Family Given for full formal names (matching VNDB), Given name in casual speech/speaker box",
            "sister_birth_order": [
                "1st (eldest): Suzakuin Momiji (朱雀院 紅葉) — Yureaka era",
                "2nd: Suzakuin Nadeshiko (朱雀院 撫子) — Setsuna era",
                "3rd: Suzakuin Miyako (朱雀院 都子) — Kizuna era",
                "4th (youngest): Suzakuin Tsubaki (朱雀院 椿) — Kizuna era",
            ],
        },
        "characters": CHARACTERS,
        "speaker_names": SPEAKER_NAMES,
        "terms": TERMS,
        "music_csv_reference": raw["music_csv_tracks"],
    }
    (GLOSS_DIR / "terms.json").write_text(
        json.dumps(terms_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    lines: list[str] = [
        "# 朱雀四重奏 -\"最強\"ノ刀姫- (Suzaku Shijuusou -\"Saikyou\" no Katana Hime-) EN Glossary",
        "# Reference: https://vndb.org/v55293 (+ KATANA series VNDB v21465 / v28712 / v47880)",
        "# Format: JP<TAB>EN<TAB>Note",
        "",
        "# --- Characters (VNDB v55293 + KATANA Series Continuity) ---",
    ]
    seen_jp: set[str] = set()
    for c in CHARACTERS:
        if c["jp"] not in seen_jp:
            lines.append(f"{c['jp']}\t{c['en']}\t{c['note']}")
            seen_jp.add(c["jp"])
    lines.append("")
    lines.append("# --- Speaker Box Labels (All 19 TEXT.DAT Speakers) ---")
    for jp, en in SPEAKER_NAMES.items():
        if jp not in seen_jp:
            lines.append(f"{jp}\t{en}\tSpeaker label")
            seen_jp.add(jp)
    lines.append("")
    lines.append("# --- World-Building, Organizations, Lore, Sword Styles & Techniques ---")
    for t in TERMS:
        if t["jp"] not in seen_jp:
            lines.append(f"{t['jp']}\t{t['en']}\t[{t['cat']}] {t['note']}")
            seen_jp.add(t["jp"])
    (GLOSS_DIR / "glossary_galtransl.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    style_md = """# Translation Style Guide — 朱雀四重奏 -"最強"ノ刀姫- (*Suzaku Shijuusou -"Saikyou" no Katana Hime-*)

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
"""
    (GLOSS_DIR / "style_guide.md").write_text(style_md, encoding="utf-8")
    print(
        f"Wrote terms.json ({len(CHARACTERS)} chars, {len(SPEAKER_NAMES)} speakers, {len(TERMS)} terms), "
        f"glossary_galtransl.txt ({len(seen_jp)} unique entries), and style_guide.md"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
