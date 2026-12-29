// Чистый книжный Typst-шаблон Библии для проекта BiblePDF (110 языков)
// Формат: книжный B5 (176 x 250 мм), 1 колонка.
// Вся навигация — через встроенные рубрики PDF слева (Завет → Раздел → Книга → Глава),
// интерактивное Содержание на стр. 2 и нативный полнотекстовый поиск (Ctrl+F / Cmd+F).

#let data = json(sys.inputs.at("data"))
#let meta = data.meta
#let ui = data.ui
#let is_rtl = meta.is_rtl

// Палитра: классическая сдержанная книжная типографика
#let col_text = rgb("#1C1917")
#let col_accent = rgb("#7C2D36")
#let col_muted = rgb("#6B6560")
#let col_border = rgb("#E2D9CE")
#let col_panel = rgb("#F7F3EC")

#let body_font = meta.body_font
#let ui_font = meta.ui_font
#let text_dir = if is_rtl { rtl } else { ltr }

#set document(
  title: meta.doc_title,
  author: meta.translation_name,
  keywords: ("Bible", meta.native_name, meta.code, meta.translation_name),
)

// Основные типографские настройки:
// hyphenate: false — слова не разрываются переносами, поэтому поиск Ctrl+F / Cmd+F находит 100% слов целиком
// ligatures включены для RTL, индийских и ЮВА письменностей (обязательно для HarfBuzz-шейпинга)
#set text(
  font: body_font,
  size: 10.6pt,
  fill: col_text,
  lang: meta.typst_lang,
  dir: text_dir,
  hyphenate: false,
  ligatures: not meta.disable_ligatures,
)

#set par(
  leading: meta.line_leading * 1em,
  spacing: meta.verse_spacing * 1em,
  justify: false,
)

#set page(
  width: 176mm,
  height: 250mm,
  margin: (top: 19mm, bottom: 18mm, left: 18mm, right: 18mm),
  header-ascent: 28%,
  footer-descent: 28%,
  header: context {
    let pg = here().page()
    if pg <= 1 { return }

    // Без колонтитула на страницах с заголовками L1 (Содержание, Ветхий/Новый Завет)
    let h1_after = query(selector(heading.where(level: 1)).after(here()))
    if h1_after.len() > 0 and h1_after.first().location().page() == pg {
      return
    }

    // Без колонтитула на первой странице новой книги (там крупный заголовок книги)
    let h2_after = query(selector(heading.where(level: 2)).after(here()))
    if h2_after.len() > 0 and h2_after.first().location().page() == pg {
      return
    }

    let h2_before = query(selector(heading.where(level: 2)).before(here()))
    if h2_before.len() == 0 { return }
    let cur_book = h2_before.last()
    let book_start_pg = cur_book.location().page()

    let h3_before = query(selector(heading.where(level: 3)).before(here()))
    let prev_ch = if h3_before.len() > 0 and h3_before.last().location().page() >= book_start_pg {
      h3_before.last()
    } else {
      none
    }

    let h3_after = query(selector(heading.where(level: 3)).after(here()))
    let on_page = ()
    for h in h3_after {
      if h.location().page() == pg {
        on_page.push(h)
      } else {
        break
      }
    }

    let first_ch = if prev_ch != none {
      prev_ch.body
    } else if on_page.len() > 0 {
      on_page.first().body
    } else {
      none
    }
    let last_ch = if on_page.len() > 0 {
      on_page.last().body
    } else {
      first_ch
    }
    let ch_label = if first_ch == none {
      ""
    } else if first_ch == last_ch {
      first_ch
    } else {
      [#first_ch — #last_ch]
    }

    set text(font: ui_font, size: 8.2pt, fill: col_muted)
    block(width: 100%, below: 0pt, [
      #grid(
        columns: (1fr, auto),
        align: (start + bottom, end + bottom),
        [
          #link(cur_book.location())[
            #text(weight: "bold", fill: col_accent)[#cur_book.body]
          ]
          #if ch_label != "" [
            #h(0.45em)#text(fill: col_border)[·]#h(0.45em)#ch_label
          ]
        ],
        [
          #link(label("sec-toc"))[#text(fill: col_muted)[#ui.back_to_toc]]
        ],
      )
      #v(3pt)
      #line(length: 100%, stroke: 0.45pt + col_border)
    ])
  },
  footer: context {
    let pg = here().page()
    if pg == 1 { return }
    set text(font: ui_font, size: 8.5pt, fill: col_muted)
    align(center)[#counter(page).display("1")]
  },
)

// ==================== 1. ТИТУЛЬНЫЙ ЛИСТ ====================
#block(width: 100%, height: 100%, inset: (x: 4mm, y: 6mm))[
  #align(center)[
    #v(14mm)
    #line(length: 48%, stroke: 1.2pt + col_accent)
    #v(3pt)
    #line(length: 32%, stroke: 0.4pt + col_border)

    #v(24mm)
    #text(font: ui_font, size: 9.5pt, tracking: 2pt, fill: col_muted, weight: "bold")[
      #upper(meta.native_name)
    ]
    #v(7mm)
    #text(font: body_font, size: 34pt, weight: "bold", fill: col_accent)[
      #meta.main_title
    ]
    #v(5mm)
    #text(font: body_font, size: 13.5pt, style: "italic", fill: col_text)[
      #meta.translation_name
    ]

    #v(14mm)
    #align(center)[
      #box(baseline: -2.2pt)[#line(length: 18mm, stroke: 0.45pt + col_border)]
      #h(4pt)
      #box(baseline: 0.5pt)[
        #polygon(fill: col_accent, (0pt, 3.5pt), (3.5pt, 0pt), (7pt, 3.5pt), (3.5pt, 7pt))
      ]
      #h(4pt)
      #box(baseline: -2.2pt)[#line(length: 18mm, stroke: 0.45pt + col_border)]
    ]

    #v(1fr)

    #block(
      width: 92%,
      fill: col_panel,
      stroke: 0.5pt + col_border,
      radius: 4pt,
      inset: (x: 12pt, y: 10pt),
    )[
      #set text(font: ui_font, size: 8.8pt, fill: col_text)
      #meta.summary_line
      #v(4pt)
      #text(size: 8pt, fill: col_muted)[#ui.search_hint]
    ]

    #v(10mm)
    #line(length: 32%, stroke: 0.4pt + col_border)
    #v(3pt)
    #line(length: 48%, stroke: 1.2pt + col_accent)
    #v(5mm)
    #text(font: ui_font, size: 8pt, fill: col_muted)[
      theholybible.site · BiblePDF · #meta.code
    ]
  ]
]

// ==================== 2. СОДЕРЖАНИЕ ====================
#pagebreak()

#block(below: 10pt)[
  #show heading: it => {
    text(font: body_font, size: 19pt, weight: "bold", fill: col_accent)[#it.body]
  }
  #heading(level: 1, outlined: true)[#ui.toc] <sec-toc>
  #v(2pt)
  #line(length: 100%, stroke: 0.8pt + col_accent)
]

#let render_book_column(col_books, show_index: true) = {
  stack(
    dir: ttb,
    spacing: 3.6pt,
    ..col_books.map(b => {
      let lbl = label("book-" + str(b.index))
      link(lbl)[
        #grid(
          columns: if show_index { (15pt, auto, 1fr, auto) } else { (auto, 1fr, auto) },
          column-gutter: 3.5pt,
          align: if show_index { (end + bottom, start + bottom, center + bottom, end + bottom) } else { (start + bottom, center + bottom, end + bottom) },
          ..(
            if show_index {
              (text(font: ui_font, size: 7.4pt, fill: col_muted)[#str(b.index).],)
            } else {
              ()
            }
          ),
          text(font: body_font, size: 9.2pt, fill: col_text)[#b.name],
          box(width: 1fr, clip: true)[
            #text(font: ui_font, size: 7.5pt, fill: col_border)[#repeat(gap: 2pt)[.]]
          ],
          context {
            let locs = query(lbl)
            let pg_num = if locs.len() > 0 { counter(page).at(locs.first().location()).first() } else { "" }
            text(font: ui_font, size: 8.2pt, fill: col_muted)[#pg_num]
          },
        )
      ]
    })
  )
}

#let render_toc_section(title_text, target_label, books_list) = {
  let mid = calc.ceil(books_list.len() / 2)
  block(breakable: true, above: 8pt, below: 8pt)[
    #link(label(target_label))[
      #text(font: ui_font, size: 10.5pt, weight: "bold", fill: col_accent)[
        #upper(title_text)
      ]
      #h(0.5em)
      #text(font: ui_font, size: 8.5pt, fill: col_muted)[(#books_list.len())]
    ]
    #v(6pt)
    #grid(
      columns: (1fr, 1fr),
      column-gutter: 14pt,
      render_book_column(books_list.slice(0, mid), show_index: true),
      render_book_column(books_list.slice(mid), show_index: true),
    )
  ]
}

#let ot_books = data.books.filter(b => b.testament == "OT")
#let nt_books = data.books.filter(b => b.testament == "NT")

#render_toc_section(ui.old_testament, "sec-ot", ot_books)
#v(6pt)
#line(length: 100%, stroke: 0.45pt + col_border)
#render_toc_section(ui.new_testament, "sec-nt", nt_books)

// ==================== 3. ВЕТХИЙ И НОВЫЙ ЗАВЕТ ====================
#let render_testament(title_text, sec_id, books_list) = {
  pagebreak()

  // Шмуцтитул Завета
  block(width: 100%, inset: (top: 14mm, bottom: 6mm))[
    #align(center)[
      #line(length: 36%, stroke: 0.8pt + col_accent)
      #v(6mm)
      #show heading: it => {
        text(font: body_font, size: 24pt, weight: "bold", fill: col_accent)[#it.body]
      }
      #heading(level: 1, outlined: true)[#title_text] #label(sec_id)
      #v(2.5mm)
      #text(font: ui_font, size: 9.5pt, fill: col_muted)[
        #books_list.len() #ui.books_label
      ]
      #v(6mm)
      #line(length: 36%, stroke: 0.8pt + col_accent)
    ]
  ]

  v(4mm)
  let mid = calc.ceil(books_list.len() / 2)
  block(
    width: 100%,
    fill: col_panel,
    stroke: 0.45pt + col_border,
    radius: 4pt,
    inset: (x: 11pt, y: 10pt),
  )[
    #grid(
      columns: (1fr, 1fr),
      column-gutter: 14pt,
      render_book_column(books_list.slice(0, mid), show_index: false),
      render_book_column(books_list.slice(mid), show_index: false),
    )
  ]

  // Книги этого Завета (чистые страницы, без дублирующей сетки глав)
  for book in books_list {
    pagebreak()
    let book_lbl_name = "book-" + str(book.index)

    // Хлебная крошка над названием книги
    block(below: 4pt)[
      #set text(font: ui_font, size: 8pt, fill: col_muted)
      #link(label("sec-toc"))[#ui.back_to_toc]
      #h(0.45em)#text(fill: col_border)[/]#h(0.45em)
      #link(label(sec_id))[#title_text]
      #if book.section_name != "" [
        #h(0.45em)#text(fill: col_border)[/]#h(0.45em)#book.section_name
      ]
    ]

    // Заголовок книги
    block(above: 6pt, below: 10pt)[
      #show heading: it => {
        text(font: body_font, size: 20pt, weight: "bold", fill: col_accent)[#it.body]
      }
      #heading(level: 2, outlined: true)[#book.name] #label(book_lbl_name)
      #v(3pt)
      #line(length: 100%, stroke: 0.8pt + col_accent)
    ]

    // Главы книги
    for (ci, ch) in book.chapters.enumerate() {
      let ch_lbl_name = "ch-" + str(book.index) + "-" + str(ch.num)

      block(
        above: if ci == 0 { 2pt } else { 14pt },
        below: 6pt,
        sticky: true,
      )[
        #show heading: it => {
          text(font: body_font, size: 12.5pt, weight: "bold", fill: col_accent)[#it.body]
        }
        #heading(level: 3, outlined: true)[#ch.title] #label(ch_lbl_name)
        #v(2pt)
        #line(length: 100%, stroke: 0.35pt + col_border)
      ]

      // Стихи главы: явный пробел после номера стиха для 100% полнотекстового поиска
      for v in ch.verses [
        #block(above: 0pt, below: 3.4pt)[
          #text(font: ui_font, size: 7.8pt, weight: "bold", fill: col_accent)[#v.num] #h(0.15em)#v.text
        ]
      ]
    }
  }
}

#render_testament(ui.old_testament, "sec-ot", ot_books)
#render_testament(ui.new_testament, "sec-nt", nt_books)
