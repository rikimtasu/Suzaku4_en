#!/usr/bin/env python3
"""Extract character, speaker, ruby, quoted-term, and BGM glossary candidates directly
from 朱雀四重奏 -"最強"ノ刀姫- (Suzaku Shijuusou) read-only game files and VNDB v55293.

Outputs:
- `work/glossary/glossary_raw_candidates.json`
- `work/glossary/vndb_v55293.json` (fetched from VNDB API if not already cached)
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import pathlib
import re
import struct
import sys
import urllib.request
from collections import Counter
from typing import Any

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from softpal_pac import decrypt_softpal_table, read_pac2_member  # noqa: E402

TEXT_DAT_HEADER = b"$TEXT_LIST__"
STORY_START_ID = 1203
STORY_END_ID = 5827
SCENE_MARKER_RE = re.compile(r"^四姉妹SP本文_\d+")
RUBY_PAIR_RE = re.compile(r"<\s*r([^<>]+?)>(.*?)<\s*/\s*r\s*>")
RUBY_OPEN_RE = re.compile(r"<\s*r[^<>]*>")
RUBY_CLOSE_RE = re.compile(r"<\s*/\s*r\s*>")

DEFAULT_GAME_DIR = pathlib.Path(r"d:\Video_Game\Visual Novel\CRYSTALiA\CRYSTALiA\朱雀四重奏-最強の刀姫-")
DEFAULT_WORKSPACE = pathlib.Path(r"d:\Documents\Suzaku4")
SERIES_VN_IDS = ["v55293", "v21465", "v23744", "v28537", "v28712", "v47880"]


def parse_text_dat(data: bytes) -> list[tuple[int, str]]:
    if not data.startswith(TEXT_DAT_HEADER) or len(data) < 16:
        raise ValueError("Invalid TEXT.DAT header")
    expected = struct.unpack_from("<I", data, 12)[0]
    entries: list[tuple[int, str]] = []
    pos = 16
    while pos + 4 <= len(data):
        idx = struct.unpack_from("<I", data, pos)[0]
        pos += 4
        end = data.index(b"\x00", pos)
        text = data[pos:end].decode("cp932", errors="strict")
        entries.append((idx, text))
        pos = end + 1
    if pos != len(data) or len(entries) != expected:
        raise ValueError(f"TEXT.DAT parse mismatch: {len(entries)}/{expected}, pos {pos}/{len(data)}")
    return entries


def strip_ruby_and_br(text: str) -> str:
    out = RUBY_OPEN_RE.sub("", text)
    out = RUBY_CLOSE_RE.sub("", out)
    out = out.replace("<br>\u3000", "").replace("<br>", "")
    return out


def fetch_vndb_cache(dst: pathlib.Path) -> dict[str, Any]:
    if dst.exists():
        return json.loads(dst.read_text(encoding="utf-8"))

    def vndb_post(endpoint: str, payload: dict[str, Any]) -> dict[str, Any]:
        req = urllib.request.Request(
            f"https://api.vndb.org/kana/{endpoint}",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "User-Agent": "Suzaku4-TL-Planner/1.0"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))

    vn_meta = vndb_post(
        "vn",
        {
            "filters": ["id", "=", "v55293"],
            "fields": "id,title,alttitle,titles{lang,title,latin,official,main},aliases,released,description,length,length_minutes,length_votes,developers{id,name,original},relations{id,title,relation,relation_official},tags{name,category,rating,spoiler}",
        },
    )
    per_vn: dict[str, list[dict[str, Any]]] = {}
    for vid in SERIES_VN_IDS:
        res = vndb_post(
            "character",
            {
                "filters": ["vn", "=", ["id", "=", vid]],
                "fields": "id,name,original,aliases,description,sex,vns{id,role,spoiler}",
                "results": 100,
            },
        )
        per_vn[vid] = res["results"]

    cache = {
        "vn": vn_meta,
        "characters_v55293": per_vn["v55293"],
        "series_characters_by_vn": per_vn,
    }
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(cache, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return cache


def discover_speakers(entries: list[tuple[int, str]]) -> Counter[str]:
    candidates: set[str] = set()
    for i in range(STORY_START_ID + 1, STORY_END_ID + 1):
        t = entries[i][1]
        prev = re.sub(r"<[^>]+>", "", entries[i - 1][1]).strip()
        if prev and (prev[0] in "「（『" or prev[-1] in "」）』"):
            if len(t) <= 22 and not any(c in t for c in "。、「」（）『』<") and not SCENE_MARKER_RE.match(t):
                candidates.add(t)

    counts: Counter[str] = Counter()
    scene_starts = [i for i in range(STORY_START_ID, STORY_END_ID + 1) if SCENE_MARKER_RE.match(entries[i][1])]
    for s_idx, sid in enumerate(scene_starts):
        eid = scene_starts[s_idx + 1] - 1 if s_idx + 1 < len(scene_starts) else STORY_END_ID
        i = sid + 1
        while i <= eid:
            raw_msg = entries[i][1]
            if i + 1 <= eid and entries[i + 1][1] in candidates:
                ch = re.sub(r"<[^>]+>", "", raw_msg).lstrip()
                ct = re.sub(r"<[^>]+>", "", raw_msg).rstrip()
                if (ch and ch[0] in "「（『") or (ct and ct[-1] in "」）』"):
                    counts[entries[i + 1][1]] += 1
                    i += 2
                    continue
            i += 1
    return counts


def parse_music_csv(raw: bytes) -> list[dict[str, Any]]:
    tracks: list[dict[str, Any]] = []
    text = raw.decode("cp932", errors="strict")
    for row in csv.reader(io.StringIO(text)):
        if len(row) >= 5:
            tracks.append(
                {
                    "index": int(row[0].strip()),
                    "flag": int(row[1].strip()),
                    "file": row[2].strip(),
                    "icon": row[3].strip(),
                    "title_jp": row[4].strip(),
                }
            )
    return tracks


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Extract Suzaku4 glossary candidates from game files + VNDB v55293")
    ap.add_argument("--game-dir", type=pathlib.Path, default=DEFAULT_GAME_DIR)
    ap.add_argument("--workspace", type=pathlib.Path, default=DEFAULT_WORKSPACE)
    args = ap.parse_args(argv)

    gloss_dir = args.workspace / "work" / "glossary"
    gloss_dir.mkdir(parents=True, exist_ok=True)

    vndb_data = fetch_vndb_cache(gloss_dir / "vndb_v55293.json")

    raw_text_enc = read_pac2_member(args.game_dir / "data.pac", "TEXT.DAT", decrypt=False)
    raw_text_dec = decrypt_softpal_table(raw_text_enc)
    entries = parse_text_dat(raw_text_dec)
    music_tracks = parse_music_csv(read_pac2_member(args.game_dir / "csv.pac", "MUSIC.CSV", decrypt=False))

    speakers = discover_speakers(entries)

    # Scan story text for ruby pairs, quoted terms, katakana words, and series character occurrences
    ruby_counts: Counter[tuple[str, str]] = Counter()
    ruby_samples: dict[tuple[str, str], str] = {}
    quoted_counts: Counter[str] = Counter()
    story_lines: list[str] = []

    for idx in range(STORY_START_ID, STORY_END_ID + 1):
        raw = entries[idx][1]
        cleaned = strip_ruby_and_br(raw)
        story_lines.append(cleaned)
        for m in RUBY_PAIR_RE.finditer(raw):
            reading = m.group(1).strip()
            base_txt = re.sub(r"<[^>]+>", "", m.group(2)).strip()
            if base_txt:
                key = (base_txt, reading)
                ruby_counts[key] += 1
                if key not in ruby_samples:
                    ruby_samples[key] = re.sub(r"<[^>]+>", "", cleaned)[:90]
        for m in re.finditer(r"『([^』]{1,28})』", cleaned):
            quoted_counts["『" + m.group(1) + "』"] += 1
        for m in re.finditer(r"《([^》]{1,28})》", cleaned):
            quoted_counts["《" + m.group(1) + "》"] += 1

    joined_story = "\n".join(story_lines)

    # Cross-reference VNDB v55293 + KATANA series characters actually present in Suzaku4
    vndb_matched: list[dict[str, Any]] = []
    seen_cids: set[str] = set()
    for vid, clist in vndb_data["series_characters_by_vn"].items():
        for c in clist:
            cid = c["id"]
            if cid in seen_cids:
                continue
            seen_cids.add(cid)
            orig = (c.get("original") or "").strip()
            if not orig:
                continue
            parts = [p for p in re.split(r"[\s　・]+", orig) if p]
            full_ns = "".join(parts)
            # Verify actual text presence (avoid false substring hits like メイ in メイド or 佐々 in 佐々木)
            hits: dict[str, int] = {}
            if full_ns in joined_story:
                hits[full_ns] = joined_story.count(full_ns)
            for p in parts:
                if p in ("メイ", "佐々", "源"):
                    continue
                if (len(p) >= 2 or p in ("椿", "旭")) and p in joined_story:
                    hits[p] = joined_story.count(p)
            if hits or vid == "v55293":
                roles = [v["role"] for v in c.get("vns", []) if v["id"] == "v55293"]
                vndb_matched.append(
                    {
                        "vndb_id": cid,
                        "source_vn": vid,
                        "v55293_role": ",".join(roles) if roles else "cameo_or_mentioned",
                        "name_en_vndb": c["name"],
                        "original_jp": orig,
                        "sex": (c.get("sex") or [None])[0],
                        "speaker_count": speakers.get(parts[-1], speakers.get(full_ns, 0)),
                        "text_hits": hits,
                    }
                )

    ruby_terms = [
        {"jp": base_txt, "reading": reading, "count": cnt, "sample": ruby_samples[(base_txt, reading)]}
        for (base_txt, reading), cnt in ruby_counts.most_common()
    ]

    out = {
        "vn": vndb_data["vn"]["results"][0],
        "stats": {
            "total_text_dat_entries": len(entries),
            "story_id_range": [STORY_START_ID, STORY_END_ID],
            "unique_speakers": len(speakers),
            "unique_ruby_pairs": len(ruby_terms),
            "music_tracks": len(music_tracks),
            "vndb_matched_characters": len(vndb_matched),
        },
        "vndb_characters": vndb_matched,
        "all_speakers": dict(speakers.most_common()),
        "ruby_terms": ruby_terms,
        "quoted_terms": dict(quoted_counts.most_common()),
        "music_csv_tracks": music_tracks,
    }
    out_path = gloss_dir / "glossary_raw_candidates.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Wrote {out_path}")
    print(f"  VNDB matched chars : {len(vndb_matched)}")
    print(f"  Speakers           : {len(speakers)}")
    print(f"  Ruby pairs         : {len(ruby_terms)}")
    print(f"  Quoted terms       : {len(quoted_counts)}")
    print(f"  MUSIC.CSV tracks   : {len(music_tracks)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
