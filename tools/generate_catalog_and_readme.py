#!/usr/bin/env python3
"""
Генерация:
  1. Корневого README.md в BiblePDF со сводной таблицей всех 110 PDF и картой мира.
  2. Веб-каталога для https://theholybible.site/pdf/ (catalog.json + index.html).
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
BUILD_DIR = ROOT_DIR / ".build"
REPORT_JSON = BUILD_DIR / "build_report.json"
LANGUAGES_JSON = Path("/Users/max/work/bible/theholybible.site/config/languages.json")
WORLD_SVG_SRC = Path("/Users/max/work/bible/BibleXML/world_coverage_110.svg")
WORLD_SVG_DST = ROOT_DIR / "world_coverage_110.svg"
WEB_PDF_DIR = BUILD_DIR / "web_pdf"


def fmt_int(n: int) -> str:
    return f"{n:,}".replace(",", " ")


def generate_readme(report: list[dict], lang_meta: dict[str, dict]) -> None:
    if WORLD_SVG_SRC.exists():
        shutil.copy2(WORLD_SVG_SRC, WORLD_SVG_DST)

    total_pages = sum(r["pages"] for r in report)
    total_verses = sum(r["verses"] for r in report)
    total_mb = sum(r["size_bytes"] for r in report) / (1024 * 1024)

    # Сортируем в том же порядке (по index из languages.json — по странам)
    rows = sorted(report, key=lambda r: lang_meta.get(r["code"], {}).get("index", 999))

    lines = [
        "# BiblePDF — Полная коллекция Библии в формате PDF на 110 языках мира",
        "",
        f"Единая открытая коллекция чистых книжных PDF-изданий полных канонических текстов Библии "
        f"(все **66 книг** Ветхого и Нового Завета) на **110 языках** (всего **{fmt_int(total_pages)} страниц**, "
        f"**{fmt_int(total_verses)} стихов**, суммарно **{total_mb:.1f} МБ**), собранная из "
        f"[BibleXML](https://github.com/mkoldaev/BibleXML).",
        "",
        "Онлайн-чтение и скачивание всех 110 PDF: **[theholybible.site/pdf/](https://theholybible.site/pdf/)**",
        "",
        "## Карта охвата мира (110 языков)",
        "",
        "![Карта охвата мира (110 языков)](./world_coverage_110.svg)",
        "",
        "## Возможности каждого PDF-файла",
        "",
        "- **Встроенные рубрики слева (PDF Outlines)** с автооткрытием (`/PageMode /UseOutlines`):",
        "  - `Содержание`",
        "  - **Ветхий Завет** → 5 канонических разделов (Пятикнижие, Исторические, Поэтические, Большие и Малые пророки) → 39 книг → главы.",
        "  - **Новый Завет** → Евангелия, Деяния, Соборные послания, Послания ап. Павла, Откровение → главы.",
        "- **Книжный формат B5 (176 × 250 мм), 1 колонка**: крупный шрифт, колонтитулы с текущей книгой и диапазоном глав, 1-страничное оглавление.",
        "- **Нативный полнотекстовый поиск (`Ctrl+F` / `Cmd+F`)**: чистый Unicode-текст без переносов слов (`hyphenate: false`).",
        "- **Поддержка всех 26 письменностей мира**: латиница, кириллица (вкл. церковнославянский), RTL (арабский, персидский, урду, пушту, курдский, синдхи, уйгурский, иврит, сирийский), CJK, индийские и ЮВА-письменности, эфиопский, армянский, грузинский, греческий.",
        "",
        "## Сборка из исходников",
        "",
        "Требования: `python3`, `PyMuPDF` (`fitz`) и `typst`.",
        "",
        "```bash",
        "# Собрать один или несколько языков",
        "python3 tools/build_pdf.py ru en",
        "",
        "# Собрать все 110 языков параллельно",
        "python3 tools/build_pdf.py --all --workers 8",
        "```",
        "",
        "## Все 110 языков проекта",
        "",
        "| № | Страна | Язык | Код | Страниц | Рубрик | PDF-файл | Перевод |",
        "|---:|---|---|---|---:|---:|---|---|",
    ]

    for pos, r in enumerate(rows, start=1):
        code = r["code"]
        size_mb = r["size_bytes"] / (1024 * 1024)
        ru_name = r["russian_name"]
        nat = r["native_name"]
        label = ru_name if ru_name == nat else f"{ru_name} ({nat})"
        lines.append(
            f"| {pos} | {r['country_ru']} | [{label}](./{code}/README.md) | `{code}` | "
            f"{fmt_int(r['pages'])} | {fmt_int(r['toc_items'])} | "
            f"[`{code}bible.pdf`](./{code}/{code}bible.pdf) ({size_mb:.2f} МБ) | {r['translation']} |"
        )

    lines.append("")
    (ROOT_DIR / "README.md").write_text("\n".join(lines), encoding="utf-8")


def generate_web_pdf_catalog(report: list[dict], lang_meta: dict[str, dict]) -> None:
    WEB_PDF_DIR.mkdir(parents=True, exist_ok=True)
    rows = sorted(report, key=lambda r: lang_meta.get(r["code"], {}).get("index", 999))

    languages_list = []
    for r in rows:
        code = r["code"]
        lm = lang_meta.get(code, {})
        languages_list.append({
            "code": code,
            "file": f"{code}bible.pdf",
            "nativeName": r["native_name"],
            "russianName": r["russian_name"],
            "englishName": lm.get("englishName", r["native_name"]),
            "countryRu": r["country_ru"],
            "translationName": r["translation"],
            "isRtl": r["is_rtl"],
            "pages": r["pages"],
            "bookmarks": r["toc_items"],
            "chapters": r["chapters"],
            "verses": r["verses"],
            "size": r["size_bytes"],
        })

    total_bytes = sum(x["size"] for x in languages_list)
    total_pages = sum(x["pages"] for x in languages_list)

    catalog = {
        "version": "1.0.0",
        "count": len(languages_list),
        "totalBytes": total_bytes,
        "totalPages": total_pages,
        "languages": languages_list,
    }
    (WEB_PDF_DIR / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    html = """<!DOCTYPE html>
<html lang="en" data-theme="paper">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>The Holy Bible in PDF (110 Languages) — theholybible.site</title>
  <meta name="description" content="Download free offline Holy Bible PDF books in 110 languages. Book format B5, 66 books, canonical left-sidebar bookmarks (Testaments, sections, books, chapters), and full-text search.">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <style>
    :root {
      --bg: #FAF8F4;
      --surface: #FFFFFF;
      --surface-2: #F3EFE7;
      --text: #1F1D1A;
      --muted: #6B655B;
      --border: #E5DFD3;
      --accent: #7C2D36;
      --accent-soft: #F5EAEB;
      --radius: 12px;
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --bg: #161513;
        --surface: #1F1E1B;
        --surface-2: #282622;
        --text: #ECE7DF;
        --muted: #A49C8F;
        --border: #33302A;
        --accent: #D47A84;
        --accent-soft: #2F1E20;
      }
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }
    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }
    .wrap { max-width: 1080px; margin: 0 auto; padding: 20px 16px 64px; }
    .topbar {
      display: flex; align-items: center; justify-content: space-between;
      gap: 12px; flex-wrap: wrap; padding-bottom: 16px; border-bottom: 1px solid var(--border);
    }
    .brand { font-weight: 700; font-size: 1.05rem; color: var(--text); }
    .nav-links { display: flex; gap: 14px; font-size: 0.92rem; flex-wrap: wrap; }
    .hero {
      margin: 24px 0 20px; padding: 24px;
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
    }
    .hero h1 { margin: 0 0 8px; font-size: 1.65rem; line-height: 1.25; }
    .hero p { margin: 0 0 12px; color: var(--muted); }
    .badges { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 12px; }
    .badge {
      display: inline-flex; align-items: center; gap: 6px;
      padding: 4px 10px; border-radius: 999px; font-size: 0.82rem; font-weight: 600;
      background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
    }
    .controls { display: flex; gap: 10px; flex-wrap: wrap; margin: 18px 0; align-items: center; }
    .search {
      flex: 1; min-width: 240px; padding: 11px 14px;
      border-radius: 10px; border: 1px solid var(--border);
      background: var(--surface); color: var(--text); font-size: 0.98rem;
    }
    .count { font-size: 0.9rem; color: var(--muted); }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(305px, 1fr));
      gap: 12px;
    }
    .card {
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 15px 16px; display: flex; flex-direction: column; gap: 10px;
      transition: border-color 0.15s ease;
    }
    .card.highlight { border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent-soft); }
    .card-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
    .lang-title { font-weight: 700; font-size: 1.02rem; }
    .lang-sub { font-size: 0.84rem; color: var(--muted); margin-top: 2px; }
    .code-pill {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 0.78rem; padding: 2px 7px; border-radius: 6px;
      background: var(--surface-2); color: var(--muted); border: 1px solid var(--border);
    }
    .meta { font-size: 0.83rem; color: var(--muted); }
    .actions { display: flex; gap: 8px; flex-wrap: wrap; margin-top: auto; }
    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 5px;
      padding: 7px 12px; border-radius: 8px; font-size: 0.86rem; font-weight: 600;
      border: 1px solid var(--border); background: var(--surface-2); color: var(--text);
      text-decoration: none;
    }
    .btn:hover { text-decoration: none; border-color: var(--accent); color: var(--accent); }
    .btn.primary { background: var(--accent); color: #fff; border-color: var(--accent); }
    .btn.primary:hover { opacity: 0.92; color: #fff; }
  </style>
</head>
<body>
  <div class="wrap">
    <header class="topbar">
      <a class="brand" href="/">theholybible.site</a>
      <nav class="nav-links">
        <a href="/">Online Reader</a>
        <a href="/j2me/">Java / J2ME</a>
        <a href="https://github.com/mkoldaev/BiblePDF" target="_blank" rel="noopener">GitHub (BiblePDF)</a>
      </nav>
    </header>

    <section class="hero">
      <h1>The Holy Bible in PDF — 110 Languages</h1>
      <p>Free offline book-format PDF editions (B5, 1 column, all 66 canonical books) with built-in left sidebar outlines (Testaments &rarr; canonical sections &rarr; books &rarr; chapters) and native full-text search (Ctrl+F / Cmd+F).</p>
      <div class="badges" id="statsBadges">
        <span class="badge">110 Languages</span>
        <span class="badge">66 Books Each</span>
        <span class="badge">B5 Book Format</span>
        <span class="badge">PDF Outlines Sidebar</span>
      </div>
    </section>

    <div class="controls">
      <input type="search" id="searchInput" class="search" placeholder="Search language (English, Русский, العربية, 中文, हिन्दी, es, ru...)" autocomplete="off">
      <span class="count" id="countLabel">Loading...</span>
    </div>

    <main class="grid" id="grid"></main>
  </div>

  <script>
    const grid = document.getElementById("grid");
    const searchInput = document.getElementById("searchInput");
    const countLabel = document.getElementById("countLabel");
    const statsBadges = document.getElementById("statsBadges");
    let allItems = [];

    function fmtSize(bytes) {
      return (bytes / (1024 * 1024)).toFixed(2) + " MB";
    }
    function esc(s) {
      return String(s || "").replace(/[&<>"']/g, (c) => ({ "&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","'":"&#39;" }[c]));
    }

    function render(items, hashCode) {
      countLabel.textContent = items.length + " / " + allItems.length + " languages";
      grid.innerHTML = items.map((item) => {
        const url = "/pdf/" + encodeURIComponent(item.code) + "/" + encodeURIComponent(item.file);
        const hi = hashCode && item.code === hashCode ? " highlight" : "";
        return `
          <article class="card${hi}" id="lang-${esc(item.code)}">
            <div class="card-head">
              <div>
                <div class="lang-title">${esc(item.nativeName)}</div>
                <div class="lang-sub">${esc(item.englishName || item.russianName)} &middot; ${esc(item.translationName)}</div>
              </div>
              <span class="code-pill">${esc(item.code)}</span>
            </div>
            <div class="meta">${item.pages.toLocaleString()} pages &middot; ${item.bookmarks.toLocaleString()} bookmarks &middot; ${fmtSize(item.size)}</div>
            <div class="actions">
              <a class="btn primary" href="${url}" download="${esc(item.file)}">&darr; Download PDF</a>
              <a class="btn" href="${url}" target="_blank" rel="noopener">Open</a>
              <a class="btn" href="/${encodeURIComponent(item.code)}/1/1">Read online</a>
            </div>
          </article>`;
      }).join("");
    }

    fetch("/pdf/catalog.json?v=1.0.0")
      .then((r) => r.json())
      .then((cat) => {
        allItems = cat.languages || [];
        const totalMb = (cat.totalBytes / (1024 * 1024)).toFixed(0);
        statsBadges.innerHTML = `
          <span class="badge">${allItems.length} Languages</span>
          <span class="badge">${cat.totalPages.toLocaleString()} Pages Total</span>
          <span class="badge">${totalMb} MB Collection</span>
          <span class="badge">PDF Outlines Sidebar</span>`;
        const hashCode = (location.hash || "").replace(/^#/, "").trim();
        render(allItems, hashCode);
        if (hashCode) {
          const el = document.getElementById("lang-" + hashCode);
          if (el) el.scrollIntoView({ behavior: "smooth", block: "center" });
        }
      })
      .catch(() => {
        countLabel.textContent = "Failed to load catalog";
      });

    searchInput.addEventListener("input", () => {
      const q = searchInput.value.trim().toLowerCase();
      if (!q) {
        render(allItems, "");
        return;
      }
      const filtered = allItems.filter((x) =>
        [x.code, x.nativeName, x.englishName, x.russianName, x.translationName, x.countryRu]
          .filter(Boolean)
          .some((v) => String(v).toLowerCase().includes(q))
      );
      render(filtered, "");
    });
  </script>
</body>
</html>
"""
    (WEB_PDF_DIR / "index.html").write_text(html, encoding="utf-8")


def main() -> None:
    report = json.loads(REPORT_JSON.read_text(encoding="utf-8"))
    lang_meta = {x["code"]: x for x in json.loads(LANGUAGES_JSON.read_text(encoding="utf-8"))}
    generate_readme(report, lang_meta)
    generate_web_pdf_catalog(report, lang_meta)
    print(f"Сгенерирован README.md ({len(report)} языков) и веб-каталог {WEB_PDF_DIR}")


if __name__ == "__main__":
    main()
