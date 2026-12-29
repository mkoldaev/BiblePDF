#!/usr/bin/env python3
"""
Генератор чистых книжных PDF-изданий Библии на 110 языков мира (формат B5, 1 колонка):
  - Встроенные левые рубрики PDF (PDF Outlines) по каноническим разделам:
    Завет → Раздел → Книга → Глава (с автооткрытием /PageMode /UseOutlines)
  - Чистый книжный набор без переносов слов (100% нативный поиск Cmd+F / Ctrl+F)
  - Автоподбор шрифтов под все 26 письменностей (включая RTL, CJK, индийские, ЮВА, сирийский, эфиопский)
  - Параллельная сборка и автоматическая проверка каждого PDF (шрифты, рубрики, размер)

Источники:
  - /Users/max/work/bible/BibleXML/<lang>/<lang>bible.xml
  - /Users/max/work/bible/BibleXML/<lang>/README.md
  - /Users/max/work/bible/theholybible.site/config/languages.json
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import fitz  # PyMuPDF

ROOT_DIR = Path(__file__).resolve().parent.parent
BIBLE_XML_DIR = Path("/Users/max/work/bible/BibleXML")
LANGUAGES_JSON = Path("/Users/max/work/bible/theholybible.site/config/languages.json")
I18N_UI_JSON = ROOT_DIR / "tools" / "i18n_ui.json"
TEMPLATE_TYP = ROOT_DIR / "templates" / "bible.typ"
BUILD_DIR = ROOT_DIR / ".build"

TYPST_LANG_MAP = {
    "ara": "ar",
    "heb": "he",
    "gr": "el",
    "du": "nl",
    "jap": "ja",
    "hin": "hi",
    "tam": "ta",
    "syr": "ar",
    "ceb": "en",
}

# Подбор цепочек шрифтов по доминирующей письменности (все предустановлены на macOS)
# В конце каждой цепочки — PT Serif/PT Sans + Arial Unicode MS для цифр и латиницы.
SCRIPT_FONTS: dict[str, tuple[list[str], list[str]]] = {
    "LATIN": (["PT Serif", "Times New Roman", "Arial Unicode MS"], ["PT Sans", "Helvetica Neue", "Arial Unicode MS"]),
    "CYRILLIC": (["PT Serif", "Times New Roman", "Arial Unicode MS"], ["PT Sans", "Helvetica Neue", "Arial Unicode MS"]),
    "GREEK": (["PT Serif", "Times New Roman", "Arial Unicode MS"], ["PT Sans", "Helvetica Neue", "Arial Unicode MS"]),
    "ARABIC": (["Geeza Pro", "Arial", "PT Serif", "Arial Unicode MS"], ["Geeza Pro", "Arial", "PT Sans", "Arial Unicode MS"]),
    "HEBREW": (["Times New Roman", "Arial Hebrew", "PT Serif", "Arial Unicode MS"], ["Arial Hebrew", "PT Sans", "Arial Unicode MS"]),
    "SYRIAC": (["Noto Sans Syriac", "PT Serif", "Arial Unicode MS"], ["Noto Sans Syriac", "PT Sans", "Arial Unicode MS"]),
    "ARMENIAN": (["Mshtakan", "Noto Sans Armenian", "PT Serif", "Arial Unicode MS"], ["Noto Sans Armenian", "PT Sans", "Arial Unicode MS"]),
    "GEORGIAN": (["SF Georgian", "PT Serif", "Arial Unicode MS"], ["SF Georgian", "PT Sans", "Arial Unicode MS"]),
    "ETHIOPIC": (["Kefa III", "PT Serif", "Arial Unicode MS"], ["Kefa III", "PT Sans", "Arial Unicode MS"]),
    "DEVANAGARI": (["Kohinoor Devanagari", "Devanagari Sangam MN", "PT Serif", "Arial Unicode MS"], ["Kohinoor Devanagari", "PT Sans", "Arial Unicode MS"]),
    "BENGALI": (["Kohinoor Bangla", "Bangla Sangam MN", "PT Serif", "Arial Unicode MS"], ["Kohinoor Bangla", "PT Sans", "Arial Unicode MS"]),
    "GUJARATI": (["Kohinoor Gujarati", "Gujarati Sangam MN", "PT Serif", "Arial Unicode MS"], ["Kohinoor Gujarati", "PT Sans", "Arial Unicode MS"]),
    "GURMUKHI": (["MuktaMahee", "Gurmukhi Sangam MN", "PT Serif", "Arial Unicode MS"], ["MuktaMahee", "PT Sans", "Arial Unicode MS"]),
    "ORIYA": (["Noto Sans Oriya", "Oriya Sangam MN", "PT Serif", "Arial Unicode MS"], ["Noto Sans Oriya", "PT Sans", "Arial Unicode MS"]),
    "TAMIL": (["Tamil Sangam MN", "Tamil MN", "PT Serif", "Arial Unicode MS"], ["Tamil Sangam MN", "PT Sans", "Arial Unicode MS"]),
    "TELUGU": (["Kohinoor Telugu", "Telugu Sangam MN", "PT Serif", "Arial Unicode MS"], ["Kohinoor Telugu", "PT Sans", "Arial Unicode MS"]),
    "KANNADA": (["Noto Sans Kannada", "Kannada Sangam MN", "PT Serif", "Arial Unicode MS"], ["Noto Sans Kannada", "PT Sans", "Arial Unicode MS"]),
    "MALAYALAM": (["Malayalam Sangam MN", "Malayalam MN", "PT Serif", "Arial Unicode MS"], ["Malayalam Sangam MN", "PT Sans", "Arial Unicode MS"]),
    "SINHALA": (["Sinhala Sangam MN", "Sinhala MN", "PT Serif", "Arial Unicode MS"], ["Sinhala Sangam MN", "PT Sans", "Arial Unicode MS"]),
    "THAI": (["Sukhumvit Set", "Thonburi", "PT Serif", "Arial Unicode MS"], ["Sukhumvit Set", "Thonburi", "PT Sans", "Arial Unicode MS"]),
    "LAO": (["Lao Sangam MN", "Lao MN", "PT Serif", "Arial Unicode MS"], ["Lao Sangam MN", "PT Sans", "Arial Unicode MS"]),
    "KHMER": (["Khmer Sangam MN", "Khmer MN", "PT Serif", "Arial Unicode MS"], ["Khmer Sangam MN", "PT Sans", "Arial Unicode MS"]),
    "MYANMAR": (["Noto Serif Myanmar", "Noto Sans Myanmar", "Myanmar Sangam MN", "PT Serif", "Arial Unicode MS"], ["Noto Sans Myanmar", "Myanmar Sangam MN", "PT Sans", "Arial Unicode MS"]),
    "CJK": (["Songti SC", "Hiragino Sans GB", "PT Serif", "Arial Unicode MS"], ["Hiragino Sans GB", "PT Sans", "Arial Unicode MS"]),
    "HIRAGANA": (["Hiragino Mincho ProN", "Hiragino Sans", "PT Serif", "Arial Unicode MS"], ["Hiragino Sans", "PT Sans", "Arial Unicode MS"]),
    "HANGUL": (["AppleMyungjo", "Apple SD Gothic Neo", "PT Serif", "Arial Unicode MS"], ["Apple SD Gothic Neo", "PT Sans", "Arial Unicode MS"]),
}

# Языки, где безопаснее отключать декоративные лигатуры ради простого поиска
SIMPLE_ALPHABET_SCRIPTS = {"LATIN", "CYRILLIC", "GREEK", "ARMENIAN", "GEORGIAN"}

# Языки, где текст RTL по письменности
RTL_SCRIPTS = {"ARABIC", "HEBREW", "SYRIAC"}

# Письменности с высокими надстрочными и подстрочными знаками (нужен увеличенный межстрочный интервал)
TALL_SCRIPTS = {
    "KHMER", "MYANMAR", "THAI", "LAO", "SINHALA",
    "DEVANAGARI", "BENGALI", "GUJARATI", "GURMUKHI", "ORIYA",
    "TAMIL", "TELUGU", "KANNADA", "MALAYALAM",
}

# Точечные уточнения шрифтов для языков с особой графикой/диакритикой
LANG_FONT_OVERRIDES: dict[str, tuple[list[str], list[str]]] = {
    "cu": (["Times New Roman", "PT Serif", "Libertinus Serif", "Arial Unicode MS"], ["PT Sans", "Times New Roman", "Arial Unicode MS"]),
    "ur": (["Geeza Pro", "Noto Nastaliq Urdu", "Arial", "PT Serif", "Arial Unicode MS"], ["Geeza Pro", "Arial", "PT Sans", "Arial Unicode MS"]),
}


def format_int_spaced(n: int) -> str:
    return f"{n:,}".replace(",", "\u00a0")


def ru_plural(n: int, form1: str, form2: str, form5: str) -> str:
    n_abs = abs(n) % 100
    if 11 <= n_abs <= 19:
        return form5
    last = n_abs % 10
    if last == 1:
        return form1
    if 2 <= last <= 4:
        return form2
    return form5


def load_languages_meta() -> dict[str, dict]:
    with LANGUAGES_JSON.open("r", encoding="utf-8") as f:
        items = json.load(f)
    return {item["code"]: item for item in items}


def extract_xml_readme_labels(code: str) -> tuple[str, str, str]:
    """Извлекает локализованные слова (книг, глав, стихов) из BibleXML/<code >/README.md."""
    readme = BIBLE_XML_DIR / code / "README.md"
    if readme.exists():
        txt = readme.read_text(encoding="utf-8", errors="ignore")
        m = re.search(
            r"\*\*66\s+([^*]+)\*\*,\s*\*\*\d[\d\s\u00a0]*\s+([^*]+)\*\*,\s*\*\*\d[\d\s\u00a0]*\s+([^*]+)\*\*",
            txt,
        )
        if m:
            return m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
    return "books", "chapters", "verses"


def detect_dominant_script(root: ET.Element) -> str:
    sample = " ".join(b.attrib.get("name", "") for b in root.findall("./booknames/book"))
    for v in root.findall(".//verse")[:120]:
        txt = "".join(v.itertext())
        if txt:
            sample += " " + txt
    counts: Counter[str] = Counter()
    for ch in sample:
        if ch.isalpha():
            uname = unicodedata.name(ch, "")
            if uname:
                counts[uname.split()[0]] += 1
    if not counts:
        return "LATIN"
    return counts.most_common(1)[0][0]


def load_ui_strings(code: str, xml_chapter_word: str) -> dict:
    with I18N_UI_JSON.open("r", encoding="utf-8") as f:
        all_ui = json.load(f)
    ui = json.loads(json.dumps(all_ui["default"]))
    if code in all_ui:
        for k, v in all_ui[code].items():
            if k == "sections" and isinstance(v, dict):
                ui["sections"].update(v)
            else:
                ui[k] = v
    if "chapter" not in ui or not ui["chapter"]:
        ui["chapter"] = xml_chapter_word or "Chapter"
    if "psalm" not in ui or not ui["psalm"]:
        ui["psalm"] = ui["chapter"]

    # Счётчики из BibleXML/<lang>/README.md (покрывают все 110 языков!)
    b_lbl, c_lbl, v_lbl = extract_xml_readme_labels(code)
    ui.setdefault("books_label", b_lbl)
    ui.setdefault("chapters_label", c_lbl)
    ui.setdefault("verses_label", v_lbl)
    return ui


def get_canonical_sections(is_synodal_nt: bool, ui_sections: dict[str, str]) -> list[dict]:
    ot = [
        {"testament": "OT", "key": "pentateuch", "title": ui_sections["pentateuch"], "start": 1, "end": 5, "direct": False},
        {"testament": "OT", "key": "historical", "title": ui_sections["historical"], "start": 6, "end": 17, "direct": False},
        {"testament": "OT", "key": "poetic", "title": ui_sections["poetic"], "start": 18, "end": 22, "direct": False},
        {"testament": "OT", "key": "major_prophets", "title": ui_sections["major_prophets"], "start": 23, "end": 27, "direct": False},
        {"testament": "OT", "key": "minor_prophets", "title": ui_sections["minor_prophets"], "start": 28, "end": 39, "direct": False},
    ]
    if is_synodal_nt:
        nt = [
            {"testament": "NT", "key": "gospels", "title": ui_sections["gospels"], "start": 40, "end": 43, "direct": False},
            {"testament": "NT", "key": "acts", "title": "", "start": 44, "end": 44, "direct": True},
            {"testament": "NT", "key": "general_epistles", "title": ui_sections["general_epistles"], "start": 45, "end": 51, "direct": False},
            {"testament": "NT", "key": "pauline_epistles", "title": ui_sections["pauline_epistles"], "start": 52, "end": 65, "direct": False},
            {"testament": "NT", "key": "revelation", "title": "", "start": 66, "end": 66, "direct": True},
        ]
    else:
        nt = [
            {"testament": "NT", "key": "gospels", "title": ui_sections["gospels"], "start": 40, "end": 43, "direct": False},
            {"testament": "NT", "key": "acts", "title": "", "start": 44, "end": 44, "direct": True},
            {"testament": "NT", "key": "pauline_epistles", "title": ui_sections["pauline_epistles"], "start": 45, "end": 58, "direct": False},
            {"testament": "NT", "key": "general_epistles", "title": ui_sections["general_epistles"], "start": 59, "end": 65, "direct": False},
            {"testament": "NT", "key": "revelation", "title": "", "start": 66, "end": 66, "direct": True},
        ]
    return ot + nt


def parse_bible_xml(code: str, lang_meta: dict) -> dict:
    xml_path = BIBLE_XML_DIR / code / f"{code}bible.xml"
    if not xml_path.exists():
        raise FileNotFoundError(f"XML не найден: {xml_path}")

    tree = ET.parse(xml_path)
    root = tree.getroot()

    dominant_script = detect_dominant_script(root)
    is_rtl = bool(lang_meta.get("isRtl", False)) or (dominant_script in RTL_SCRIPTS)

    version_text = (root.findtext("./descripion/version") or "").strip()
    ch_el = root.find("./chapterviews/chapter")
    xml_chapter_word = ch_el.attrib.get("name", "").strip() if ch_el is not None else ""

    ui = load_ui_strings(code, xml_chapter_word)

    book_texts = {bt.attrib["id"]: bt for bt in root.findall("./booktext")}
    book_nodes = root.findall("./booknames/book")

    # Синодальный vs западный порядок Нового Завета
    is_synodal_nt = False
    if len(book_nodes) >= 52:
        b45_bt = book_texts.get(book_nodes[44].attrib["idbook"])
        b52_bt = book_texts.get(book_nodes[51].attrib["idbook"])
        if b45_bt is not None and b52_bt is not None:
            if len(b45_bt.findall("./chapter")) == 5 and len(b52_bt.findall("./chapter")) == 16:
                is_synodal_nt = True

    sections = get_canonical_sections(is_synodal_nt, ui["sections"])
    book_to_section: dict[int, str] = {}
    for sec in sections:
        for bidx in range(sec["start"], sec["end"] + 1):
            book_to_section[bidx] = "" if sec["direct"] else sec["title"]

    books = []
    total_chapters = 0
    total_verses = 0

    for idx, bnode in enumerate(book_nodes, start=1):
        bid = bnode.attrib["idbook"]
        bname = bnode.attrib["name"].strip()
        testament = "OT" if idx <= 39 else "NT"
        is_psalms = (idx == 19)

        bt = book_texts.get(bid)
        chapters = []
        if bt is not None:
            for ch_node in bt.findall("./chapter"):
                cid = ch_node.attrib.get("id", "")
                cnum = cid.split(".")[-1] if "." in cid else str(len(chapters) + 1)

                prefix = ui["psalm"] if is_psalms else ui["chapter"]
                if code in ("zh", "jap"):
                    ch_title = f"第{cnum}{prefix}"
                elif code == "ko":
                    ch_title = f"{cnum}{prefix}"
                else:
                    ch_title = f"{prefix} {cnum}"

                verses = []
                for v_node in ch_node.findall("./verse"):
                    vid = v_node.attrib.get("id", "")
                    vnum = vid.split(".")[-1] if "." in vid else str(len(verses) + 1)
                    vtext = "".join(v_node.itertext())
                    vtext = re.sub(r"\s+", " ", vtext).strip()
                    if vtext:
                        verses.append({"num": vnum, "text": vtext})

                if verses:
                    chapters.append({
                        "num": cnum,
                        "title": ch_title,
                        "verses": verses,
                    })
                    total_chapters += 1
                    total_verses += len(verses)

        books.append({
            "index": idx,
            "id": bid,
            "name": bname,
            "testament": testament,
            "section_name": book_to_section.get(idx, ""),
            "is_psalms": is_psalms,
            "chapters": chapters,
        })

    if code in LANG_FONT_OVERRIDES:
        body_font, ui_font = LANG_FONT_OVERRIDES[code]
    else:
        body_font, ui_font = SCRIPT_FONTS.get(dominant_script, SCRIPT_FONTS["LATIN"])

    main_title = (lang_meta.get("iconLabel") or "").strip() or "Bible"
    translation_name = (lang_meta.get("translationName") or "").strip() or version_text
    if code == "ru" and translation_name == "Синодальный перевод":
        translation_name = "Русский Синодальный перевод"

    doc_title = f"{main_title} — {translation_name}"
    if code == "ru":
        summary_line = (
            f"{len(books)} {ru_plural(len(books), 'книга', 'книги', 'книг')}  ·  "
            f"{format_int_spaced(total_chapters)} {ru_plural(total_chapters, 'глава', 'главы', 'глав')}  ·  "
            f"{format_int_spaced(total_verses)} {ru_plural(total_verses, 'стих', 'стиха', 'стихов')}"
        )
    else:
        summary_line = (
            f"{len(books)} {ui['books_label']}  ·  "
            f"{format_int_spaced(total_chapters)} {ui['chapters_label']}  ·  "
            f"{format_int_spaced(total_verses)} {ui['verses_label']}"
        )

    return {
        "meta": {
            "code": code,
            "native_name": lang_meta.get("nativeName", code),
            "russian_name": lang_meta.get("russianName", code),
            "english_name": lang_meta.get("englishName", code),
            "country_ru": lang_meta.get("countryRu", ""),
            "main_title": main_title,
            "translation_name": translation_name,
            "version_xml": version_text,
            "doc_title": doc_title,
            "summary_line": summary_line,
            "dominant_script": dominant_script,
            "is_rtl": is_rtl,
            "disable_ligatures": (dominant_script in SIMPLE_ALPHABET_SCRIPTS) and (not is_rtl),
            "line_leading": 1.05 if dominant_script in TALL_SCRIPTS else 0.65,
            "verse_spacing": 0.48 if dominant_script in TALL_SCRIPTS else 0.34,
            "is_synodal_nt": is_synodal_nt,
            "typst_lang": TYPST_LANG_MAP.get(code, code if len(code) == 2 else "en"),
            "body_font": body_font,
            "ui_font": ui_font,
            "book_count": len(books),
            "chapter_count": total_chapters,
            "chapter_count_fmt": format_int_spaced(total_chapters),
            "verse_count": total_verses,
            "verse_count_fmt": format_int_spaced(total_verses),
        },
        "ui": ui,
        "sections": sections,
        "books": books,
    }


def build_canonical_toc(raw_toc: list, data: dict) -> list:
    accent_rgb = (0.486, 0.176, 0.212)

    toc_entry = None
    ot_entry = None
    nt_entry = None
    books_toc: list[tuple[list, list[list]]] = []

    l1_seen = 0
    for item in raw_toc:
        lvl = item[0]
        if lvl == 1:
            l1_seen += 1
            if l1_seen == 1:
                toc_entry = item
            elif l1_seen == 2:
                ot_entry = item
            elif l1_seen == 3:
                nt_entry = item
        elif lvl == 2:
            books_toc.append((item, []))
        elif lvl == 3 and books_toc:
            books_toc[-1][1].append(item)

    if len(books_toc) != 66 or not (toc_entry and ot_entry and nt_entry):
        return raw_toc

    def clone_dest(item: list, bold: bool = False, color: tuple | None = None, collapsed: bool = False) -> dict:
        d = dict(item[3]) if len(item) > 3 and isinstance(item[3], dict) else {}
        d["bold"] = bold
        d["italic"] = False
        if color is not None:
            d["color"] = color
        elif "color" in d:
            del d["color"]
        d["collapse"] = collapsed
        return d

    new_toc: list = []
    new_toc.append([1, toc_entry[1], toc_entry[2], clone_dest(toc_entry, bold=True, color=accent_rgb)])

    for testament_code, t_entry in (("OT", ot_entry), ("NT", nt_entry)):
        new_toc.append([1, t_entry[1], t_entry[2], clone_dest(t_entry, bold=True, color=accent_rgb, collapsed=False)])

        for sec in data["sections"]:
            if sec["testament"] != testament_code:
                continue
            if sec["direct"]:
                b_item, ch_items = books_toc[sec["start"] - 1]
                new_toc.append([2, b_item[1], b_item[2], clone_dest(b_item, bold=True, collapsed=True)])
                for ch in ch_items:
                    new_toc.append([3, ch[1], ch[2], clone_dest(ch, bold=False)])
            else:
                count = sec["end"] - sec["start"] + 1
                first_book_item = books_toc[sec["start"] - 1][0]
                sec_title = f"{sec['title']} ({count})"
                new_toc.append([2, sec_title, first_book_item[2], clone_dest(first_book_item, bold=True, collapsed=True)])
                for bidx in range(sec["start"], sec["end"] + 1):
                    b_item, ch_items = books_toc[bidx - 1]
                    new_toc.append([3, b_item[1], b_item[2], clone_dest(b_item, bold=False, collapsed=True)])
                    for ch in ch_items:
                        new_toc.append([4, ch[1], ch[2], clone_dest(ch, bold=False)])

    return new_toc


def enforce_outline_collapse(doc: fitz.Document) -> None:
    outlines_ref = doc.xref_get_key(doc.pdf_catalog(), "Outlines")
    if outlines_ref[0] != "xref":
        return

    def count_direct_children(parent_xref: int) -> list[int]:
        children = []
        cur = doc.xref_get_key(parent_xref, "First")
        while cur[0] == "xref":
            cx = int(cur[1].split()[0])
            children.append(cx)
            cur = doc.xref_get_key(cx, "Next")
        return children

    root_xref = int(outlines_ref[1].split()[0])
    visible_total = 0

    for l1_xref in count_direct_children(root_xref):
        visible_total += 1
        l2_children = count_direct_children(l1_xref)
        for l2_xref in l2_children:
            l3_children = count_direct_children(l2_xref)
            for l3_xref in l3_children:
                l4_children = count_direct_children(l3_xref)
                if l4_children:
                    doc.xref_set_key(l3_xref, "Count", str(-len(l4_children)))
            if l3_children:
                doc.xref_set_key(l2_xref, "Count", str(-len(l3_children)))
        if l2_children:
            doc.xref_set_key(l1_xref, "Count", str(len(l2_children)))
            visible_total += len(l2_children)

    doc.xref_set_key(root_xref, "Count", str(visible_total))


def postprocess_pdf(raw_pdf: Path, out_pdf: Path, data: dict) -> dict:
    meta = data["meta"]
    doc = fitz.open(raw_pdf)

    raw_toc = doc.get_toc(simple=False)
    canonical_toc = build_canonical_toc(raw_toc, data)
    if canonical_toc:
        doc.set_toc(canonical_toc, collapse=2)
        enforce_outline_collapse(doc)

    catalog_xref = doc.pdf_catalog()
    doc.xref_set_key(catalog_xref, "PageMode", "/UseOutlines")

    doc.set_metadata({
        "title": meta["doc_title"],
        "author": meta["translation_name"],
        "subject": f"Full Bible PDF ({meta['native_name']}, {meta['book_count']} books, {meta['chapter_count']} chapters)",
        "keywords": f"Bible, {meta['native_name']}, {meta['code']}, {meta['translation_name']}",
        "creator": "BiblePDF (Typst + PyMuPDF)",
    })

    # Автопроверка: нет ли шрифта LastResort на контрольных страницах
    pages = len(doc)
    sample_pages = sorted({0, 1, 2, 3, min(4, pages - 1), pages // 2, max(0, pages - 2), pages - 1})
    has_last_resort = False
    embedded_fonts: set[str] = set()
    for pno in sample_pages:
        for f in doc[pno].get_fonts():
            fname = f[3] or ""
            embedded_fonts.add(fname)
            if "LastResort" in fname:
                has_last_resort = True

    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    tmp_out = out_pdf.with_suffix(".tmp.pdf")
    doc.save(
        tmp_out,
        garbage=3,
        deflate=True,
        use_objstms=True,
    )
    toc_count = len(canonical_toc)
    doc.close()

    tmp_out.replace(out_pdf)
    return {
        "pages": pages,
        "toc_items": toc_count,
        "size_bytes": out_pdf.stat().st_size,
        "has_last_resort": has_last_resort,
        "fonts": sorted(embedded_fonts),
    }


def write_lang_readme(code: str, data: dict, stats: dict) -> None:
    meta = data["meta"]
    pdf_name = f"{code}bible.pdf"
    size_mb = stats["size_bytes"] / (1024 * 1024)
    readme_path = ROOT_DIR / code / "README.md"

    content = f"""# Библия (PDF) — {meta['russian_name']} ({meta['native_name']}, `{code}`)

- **PDF-файл**: [`{pdf_name}`](./{pdf_name}) ({size_mb:.2f} МБ)
- **Язык**: {meta['russian_name']} ({meta['native_name']})
- **Страны**: {meta['country_ru']}
- **Перевод**: {meta['translation_name']}
- **Состав**: **{meta['book_count']} книг**, **{meta['chapter_count_fmt']} глав**, **{meta['verse_count_fmt']} стихов**
- **Страниц**: **{stats['pages']}** (книжный формат B5, 1 колонка)
- **Рубрик в левом меню PDF**: **{stats['toc_items']}** (Заветы → канонические разделы → 66 книг → все главы)

## Особенности PDF-издания

- **Встроенные рубрики слева (PDF Outlines)** открываются автоматически (`/PageMode /UseOutlines`):
  - **Ветхий Завет** → 5 канонических разделов → 39 книг → главы.
  - **Новый Завет** → Евангелия, Деяния, Соборные послания, Послания ап. Павла, Откровение → главы.
- **Полнотекстовый поиск (`Cmd+F` / `Ctrl+F`)** работает нативно во всех PDF-просмотрщиках: весь текст хранится в Unicode с отключёнными переносами слов.
"""
    readme_path.write_text(content, encoding="utf-8")


def build_language(code: str, all_langs: dict[str, dict]) -> dict:
    t0 = time.time()
    if code not in all_langs:
        raise ValueError(f"Неизвестный код языка: {code}")

    lang_meta = all_langs[code]
    data = parse_bible_xml(code, lang_meta)

    lang_build_dir = BUILD_DIR / code
    lang_build_dir.mkdir(parents=True, exist_ok=True)
    data_json = lang_build_dir / "data.json"
    raw_pdf = lang_build_dir / f"{code}bible.raw.pdf"
    out_pdf = ROOT_DIR / code / f"{code}bible.pdf"

    with data_json.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)

    rel_data = "/" + os.path.relpath(data_json, ROOT_DIR).replace(os.sep, "/")
    cmd = [
        "typst",
        "compile",
        "--root",
        str(ROOT_DIR),
        "--input",
        f"data={rel_data}",
        str(TEMPLATE_TYP),
        str(raw_pdf),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Ошибка Typst для {code}:\n{res.stderr}\n{res.stdout}")

    stats = postprocess_pdf(raw_pdf, out_pdf, data)
    write_lang_readme(code, data, stats)

    # Удаляем промежуточные артефакты конкретного языка (чтобы не занимать диск)
    try:
        raw_pdf.unlink(missing_ok=True)
        data_json.unlink(missing_ok=True)
    except OSError:
        pass

    elapsed = time.time() - t0
    stats.update({
        "elapsed_sec": round(elapsed, 2),
        "code": code,
        "script": data["meta"]["dominant_script"],
        "is_rtl": data["meta"]["is_rtl"],
        "chapters": data["meta"]["chapter_count"],
        "verses": data["meta"]["verse_count"],
        "translation": data["meta"]["translation_name"],
        "russian_name": data["meta"]["russian_name"],
        "native_name": data["meta"]["native_name"],
        "country_ru": data["meta"]["country_ru"],
        "pdf_path": str(out_pdf),
    })
    return stats


def _worker(args_tuple: tuple[str, dict]) -> tuple[str, dict | None, str | None]:
    code, all_langs = args_tuple
    try:
        return code, build_language(code, all_langs), None
    except Exception as e:
        return code, None, str(e)


def main() -> int:
    parser = argparse.ArgumentParser(description="Сборка PDF Библии из BibleXML")
    parser.add_argument("langs", nargs="*", help="Коды языков (например: ru en) или --all")
    parser.add_argument("--all", action="store_true", help="Собрать все 110 языков")
    parser.add_argument("--workers", type=int, default=8, help="Количество параллельных процессов (по умолчанию 8)")
    args = parser.parse_args()

    all_langs = load_languages_meta()
    codes = sorted(all_langs.keys()) if args.all else args.langs
    if not codes:
        parser.print_help()
        return 1

    t_start = time.time()
    results: list[dict] = []
    errors: list[tuple[str, str]] = []

    if len(codes) == 1 or args.workers <= 1:
        for code in codes:
            _, st, err = _worker((code, all_langs))
            if err:
                errors.append((code, err))
                print(f"[ERR] {code}: {err}", file=sys.stderr)
            else:
                results.append(st)
                warn = " [WARN:LastResort]" if st["has_last_resort"] else ""
                print(
                    f"[OK] {code:4s} | {st['script']:10s} | {st['pages']:4d} стр. | "
                    f"{st['toc_items']:4d} руб. | {st['size_bytes']/1024/1024:5.2f} МБ | "
                    f"{st['elapsed_sec']:5.2f}s{warn}",
                    flush=True,
                )
    else:
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
            futs = [pool.submit(_worker, (c, all_langs)) for c in codes]
            done_cnt = 0
            total = len(codes)
            for fut in concurrent.futures.as_completed(futs):
                code, st, err = fut.result()
                done_cnt += 1
                if err:
                    errors.append((code, err))
                    print(f"[{done_cnt:3d}/{total}] [ERR] {code}: {err}", file=sys.stderr, flush=True)
                else:
                    results.append(st)
                    warn = " [WARN:LastResort]" if st["has_last_resort"] else ""
                    print(
                        f"[{done_cnt:3d}/{total}] [OK] {code:4s} | {st['script']:10s} | {st['pages']:4d} стр. | "
                        f"{st['toc_items']:4d} руб. | {st['size_bytes']/1024/1024:5.2f} МБ | "
                        f"{st['elapsed_sec']:5.2f}s{warn}",
                        flush=True,
                    )

    total_sec = time.time() - t_start
    total_mb = sum(r["size_bytes"] for r in results) / (1024 * 1024)
    lr_langs = [r["code"] for r in results if r["has_last_resort"]]
    print(f"\n=== ИТОГО: {len(results)}/{len(codes)} OK, {len(errors)} ошибок, {total_mb:.1f} МБ, {total_sec:.1f} сек ===")
    if lr_langs:
        print(f"ВНИМАНИЕ — LastResort обнаружен в: {', '.join(sorted(lr_langs))}")

    if args.all:
        BUILD_DIR.mkdir(parents=True, exist_ok=True)
        report_path = BUILD_DIR / "build_report.json"
        results.sort(key=lambda x: x["code"])
        report_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Отчёт сохранён: {report_path}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
